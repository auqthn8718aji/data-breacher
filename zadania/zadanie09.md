1.
# HELP log_attempts_total licznik ile sprawdzen zostalo pobranych z pamieci redisa a ile z bazy
# TYPE log_attempts_total counter
log_attempts_total{found="false"} 12.0
log_attempts_total{found="true"} 8.0

w grafanie takie same jak powyzej, poniewaz najpierw posprawdzalem rozne hasla a dopiero pozniej uruchomilem wgeta

Q: dlaczego etykietą licznika jest tylko found, a nie hash_prefix (dwa powody: prywatność i liczba szeregów czasowych w Prometheusie)?
Prywatnosc: hash_prefix to fragment skrotu hasla uzytkownika. Etykiety trafiaja do /metrics, Prometheusa i Grafany, wiec te dane widzialby kazdy, kto 
ma do nich dostep.
Liczba szeregow: kazda wartosc etykiety to osobny szereg czasowy. Prefiks 5 znakow hex daje do 16^5, czyli ok. 1 mln szeregow, co zapycha pamiec 
Prometheusa. found ma tylko 2 wartosci.

Q: co się dzieje z licznikiem po docker compose up -d --build log i dlaczego?
A: Wraca do zera. Licznik zyje w pamieci procesu, a --build tworzy nowy kontener, bez zapisu na dysk. Prometheus rozpoznaje reset, wiec rate() 
i increase() licza poprawnie, ale surowa wartosc w Grafanie spadnie do 0. Szereg z dana etykieta pojawi sie dopiero po pierwszym .inc().
Chyba ze obraz i konfiguracja sie nie zmienila, wtedy kontener nie jest odtwarzany i licznik jest taki sam jaki byl.

2.
https://github.com/auqthn8718aji/data-breacher/actions/runs/46145292691

Usluga log zapisala probe:
Run docker compose logs log | grep "'hash_prefix': '7c4a8'"
time="2026-11-28T12:35:41Z" level=warning msg="The \"GRAFANA_PASSWORD\" variable is not set. Defaulting to a blank string."
log-1  | log: {'time': '2026-11-28T12:35:41+00:00', 'hash_prefix': '7c4a8', 'found': True}

Q: dlaczego test dymny sprawdza log usługi log, skoro odpowiedź dla użytkownika i tak przychodzi z backendu?
A: Odpowiedz dla uzytkownika nie dowodzi, ze logowanie dziala. Backend odpowie takze wtedy, gdy log lezy albo jest zle podpiety. Wpis z hash_prefix 
w logach log potwierdza, ze caly lancuch (frontend, backend, log) dziala i ze zapisywane sa tylko metadane (5 znakow prefiksu).

3.
$ curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{
  "found": false
}
 czas: 0.024568s
$ docker compose exec db psql -U breach -d breachdb -c "INSERT INTO leaked_hashes VALUES ('bc45408273d7e1914b741c3407b0b559764f7876');"
INSERT 0 1
$ curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{
  "found": false
}
 czas: 0.008469s
$ docker compose exec redis redis-cli TTL bc45408273d7e1914b741c3407b0b559764f7876
(integer) 245
$ docker compose exec redis redis-cli DEL bc45408273d7e1914b741c3407b0b559764f7876
(integer) 1
$ curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{
  "found": true
}
 czas: 0.017305s
kaisuis@full-hp:~/metody/data-breacher$ docker compose stop redis
[+] stop 1/1
 ✔ Container data-breacher-redis-1 Stopped                                                                                                         0.3s
$ curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{
  "found": true
}
 czas: 4.016387s



$ docker compose logs backend --tail 50
backend-1  | check: hash=bc454... cache=miss
backend-1  | 172.20.0.6 - - [28/Nov/2026 12:50:03] "POST /check HTTP/1.1" 200 -
[...]
backend-1  | check: hash=bc454... cache=hit
backend-1  | 172.20.0.6 - - [28/Nov/2026 12:50:11] "POST /check HTTP/1.1" 200 -
[...]
backend-1  | check: hash=bc454... cache=miss
backend-1  | 172.20.0.6 - - [28/Nov/2026 12:51:49] "POST /check HTTP/1.1" 200 -
[...]
backend-1  | check: hash=bc454... cache=niedostępny
backend-1  | 172.20.0.6 - - [28/Nov/2026 12:52:23] "POST /check HTTP/1.1" 200 -

Q: dlaczego backend odpowiadał false, choć skrót był w bazie?
Pierwsze zapytanie dalo cache=miss. Skrotu jeszcze nie bylo w bazie, wiec backend zapisal w Redisie wynik false z TTL. 
Potem skrot wstawiono do bazy, ale kolejne zapytanie dostalo cache=hit ze starym false. Po DEL klucza byl miss, backend zapytal baze i zwrocil true.

Q: jak można by to naprawić (dwa sposoby)?
1. Uniewazniac cache przy zmianie danych: po INSERT do leaked_hashes usuwac klucz z Redisa.
2. Nie cache'owac wynikow negatywnych albo dac im bardzo krotki TTL (np. kilka sekund), a pozytywne trzymac dluzej.

Q: co by się stało przy zatrzymanym Redisie, gdyby w find_cached nie było except redis.RedisError.
ConnectionError poleci do gory, a Flask zwroci uzytkownikowi blad 500. Backend nie przejdzie do bazy, choc moglby bez problemu odpowiedziec. 
Dzieki except cache jest tylko optymalizacja: przy awarii Redisa backend loguje cache=niedostepny, pyta baze i odpowiada, wolniej (4 s zamiast 0,01 s), ale poprawnie.
