1.
[+] up 5/6
 ✔ Image breach-checker-frontend       Built                                                                                                                                                                        1.0s
 ✔ Image breach-checker-backend        Built                                                                                                                                                                        1.0s
 ✔ Network breach-checker_default      Created                                                                                                                                                                      0.0s
 - Container breach-checker-db-1       Waiting                                                                                                                                                                      2.5s
 ✔ Container breach-checker-backend-1  Created                                                                                                                                                                      0.1s
 ✔ Container breach-checker-frontend-1 Created 

 ✔ Image breach-checker-frontend       Built                                                                                                                                                                        1.0s
 ✔ Image breach-checker-backend        Built                                                                                                                                                                        1.0s
 ✔ Network breach-checker_default      Created                                                                                                                                                                      0.0s
 ✔ Container breach-checker-db-1       Healthy                                                                                                                                                                      5.8s
 ✔ Container breach-checker-backend-1  Started                                                                                                                                                                      5.9s
 ✔ Container breach-checker-frontend-1 Started                                                                                                                                                                      5.9s
PS C:\Users\Student\ts\breach-checker> docker compose ps
NAME                        IMAGE                     COMMAND                  SERVICE    CREATED          STATUS                    PORTS
breach-checker-backend-1    breach-checker-backend    "python app.py"          backend    53 seconds ago   Up 47 seconds (healthy)   5000/tcp
breach-checker-db-1         postgres:16-alpine        "docker-entrypoint.s…"   db         53 seconds ago   Up 52 seconds (healthy)   5432/tcp
breach-checker-frontend-1   breach-checker-frontend   "/docker-entrypoint.…"   frontend   53 seconds ago   Up 47 seconds             0.0.0.0:8080->80/tcp, [::]:8080->80/tcp

2.
po INSERT:
$ curl -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}
po down + up:
Student@Lab04-len8 UCRT64 ~/ts/breach-checker (main)
$ curl -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}
po down -v + up:
Student@Lab04-len8 UCRT64 ~/ts/breach-checker (main)
$ curl -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":false}


Q: dlaczego skrót przetrwal down, a nie przetrwał down -v?
A: hash przetrwal down, poniewaz polecenie down(bez -v) nie usuwa wolumenu w ktorym sa pliki bazy danych. Natomiast down -v usuwa ten wolumen, dlatego hash nie przetrwal down -v.
Q: dlaczego po down -v w bazie znów są 89 skróty z próbki, choć cała baza została skasowana.
A: poniewaz gdy baza nie istnieje(zostala usunieta), init.sql tworzy ja na nowo, a nastepnie wczytywane sa do niej hashe z pliku z hashami

3.
$ docker compose ps
NAME                       IMAGE                    COMMAND                  SERVICE    CREATED          STATUS                            PORTS
data-breacher-backend-1    data-breacher-backend    "python app.py"          backend    9 seconds ago    Up 2 seconds (health: starting)   5000/tcp
data-breacher-backend-2    data-breacher-backend    "python app.py"          backend    9 seconds ago    Up 2 seconds (health: starting)   5000/tcp
data-breacher-backend-3    data-breacher-backend    "python app.py"          backend    9 seconds ago    Up 2 seconds (health: starting)   5000/tcp
data-breacher-db-1         postgres:16-alpine       "docker-entrypoint.s…"   db         10 seconds ago   Up 8 seconds (healthy)            5432/tcp
data-breacher-frontend-1   data-breacher-frontend   "/docker-entrypoint.…"   frontend   9 seconds ago    Up 2 seconds                      0.0.0.0:8080->80/tcp, [::]:8080->80/tcp

$ docker compose exec frontend nslookup backend
Server:         127.0.0.11
Address:        127.0.0.11:53

Non-authoritative answer:

Non-authoritative answer:
Name:   backend
Address: 172.20.0.5
Name:   backend
Address: 172.20.0.4
Name:   backend
Address: 172.20.0.3

Logi przed restartem:
backend-3  | check: hash=7110e...
backend-3  | 172.20.0.6 - - [02/Nov/2026 11:00:04] "POST /check HTTP/1.1" 200 -
backend-3  | 127.0.0.1 - - [02/Nov/2026 11:00:04] "GET /health HTTP/1.1" 200 -
backend-3  | check: hash=7110e...
backend-3  | 172.20.0.6 - - [02/Nov/2026 11:00:07] "POST /check HTTP/1.1" 200 -
backend-3  | check: hash=7110e...
backend-3  | 172.20.0.6 - - [02/Nov/2026 11:00:07] "POST /check HTTP/1.1" 200 -
backend-3  | check: hash=7110e...
backend-3  | 172.20.0.6 - - [02/Nov/2026 11:00:08] "POST /check HTTP/1.1" 200 -

backend-2  | check: hash=7110e...
backend-2  | 172.20.0.6 - - [02/Nov/2026 11:00:06] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=7110e...
backend-2  | 172.20.0.6 - - [02/Nov/2026 11:00:07] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=7110e...
backend-2  | 172.20.0.6 - - [02/Nov/2026 11:00:08] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=7110e...
backend-2  | 172.20.0.6 - - [02/Nov/2026 11:00:08] "POST /check HTTP/1.1" 200 -

backend-1  | check: hash=7110e...
backend-1  | 172.20.0.6 - - [02/Nov/2026 11:00:07] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=7110e...
backend-1  | 172.20.0.6 - - [02/Nov/2026 11:00:07] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=7110e...
backend-1  | 172.20.0.6 - - [02/Nov/2026 11:00:08] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=7110e...
backend-1  | 172.20.0.6 - - [02/Nov/2026 11:00:08] "POST /check HTTP/1.1" 200 -


Logi po restarcie:
backend-2  | check: hash=20eab...
backend-2  | 172.20.0.6 - - [02/Nov/2026 12:43:23] "POST /check HTTP/1.1" 200 -
backend-2  | 127.0.0.1 - - [02/Nov/2026 12:43:23] "GET /health HTTP/1.1" 200 -
backend-2  | check: hash=20eab...
backend-2  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=20eab...
backend-2  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=20eab...
backend-2  | 172.20.0.6 - - [02/Nov/2026 12:43:25] "POST /check HTTP/1.1" 200 -

backend-1  | check: hash=20eab...
backend-1  | 172.20.0.6 - - [02/Nov/2026 12:43:23] "POST /check HTTP/1.1" 200 -
backend-1  | 127.0.0.1 - - [02/Nov/2026 12:43:23] "GET /health HTTP/1.1" 200 -
backend-1  | check: hash=20eab...
backend-1  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=20eab...
backend-1  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=20eab...
backend-1  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-1  | 127.0.0.1 - - [02/Nov/2026 12:43:28] "GET /health HTTP/1.1" 200 -

backend-3  | check: hash=20eab...
backend-3  | 172.20.0.6 - - [02/Nov/2026 12:43:23] "POST /check HTTP/1.1" 200 -
backend-3  | check: hash=20eab...
backend-3  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-3  | check: hash=20eab...
backend-3  | 172.20.0.6 - - [02/Nov/2026 12:43:24] "POST /check HTTP/1.1" 200 -
backend-3  | check: hash=20eab...
backend-3  | 172.20.0.6 - - [02/Nov/2026 12:43:25] "POST /check HTTP/1.1" 200 -
backend-3  | 127.0.0.1 - - [02/Nov/2026 12:43:28] "GET /health HTTP/1.1" 200 -


Q: dlaczego przed restartem frontendu ruch trafiał do jednej repliki (wskazówka: kiedy nginx tłumaczy nazwę backend na adresy - patrz krok 2)?
A: Ruch przed restartem frontendu powinnien trafiac do jednej repliki bo nginx rozwiazuje nazwe backend przy samym composie, ale wbrew przewidywaniom tak sie nie stalo. Nginx rozkladal ruch rownomiernie pomiedzy wszystkie 3 kontenery backendu. Zarowno przed, jak i po restarcie.
Prawdopodobnie przy pierwszym uruchomieniu 3 kontenery backendu zostaly stworzone przed frontendem -> nginx dostal liste 3 ipkow tych kontenerow i rozkladal ruch pomiedzy wszystkie 3 od poczatku, wiec restart nic nie zmienil, jezeli istnialby jeden kontener backendu, potem zostal stworzony frontend to mialby on tylko 1 adres ip backendu i ruch trafialby do jednej repliki a po restarcie dostalby liste z 3ma i ruch bylby wysylany do 3 replik.
Q: dlaczego skalowanie byłoby niemożliwe, gdyby backend nadal miał ports: "5000:5000"?
A: Poniewaz nie da sie przypisac trzem kontenerom jednego(tego samego) portu host'a, jeden port hosta moze byc zmapowany z jednym portem kontenera.
