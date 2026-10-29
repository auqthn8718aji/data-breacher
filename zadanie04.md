1.
curl -X GET http://localhost:5000/health
{"status":"ok"}

docker logs backend
172.18.0.1 - - [29/Oct/2026 13:32:33] "GET /health HTTP/1.1" 200 -

2.
docker run --rm --network breach-net healthcheck-probe
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed
  0      0   0      0   0      0      0      0                              0{"status":"ok"}
100     16 100     16   0      0   4275      0                              0
backend: OK

docker run --rm healthcheck-probe
curl: (6) Could not resolve host: backend (Domain name not found)
backend: UNREACHABLE

docker run --rm --network breach-net healthcheck-probe
curl: (6) Could not resolve host: backend (Domain name not found)
backend: UNREACHABLE


Q: dlaczego bez --network nazwa backend nie działa, choć backend jest uruchomiony?
A: ponieważ nazwa backend jest konwertowana na adres ip, dzieki DNSowi wewnatrz sieci breach-net.
Gdy kontener healthcheck-probe nie jest w user-defined sieci moze sie komunikowac z backendem, jedynie po adresie IP,
nie ma DNS'a ktory moglby rozwiazywac nazwy, dlatego nazwa backend nie dziala.

3.
Warstwa zapisywalna:
$ docker exec backend sh -c "echo notatka > /tmp/notatka.txt"
$ docker exec backend cat /tmp/notatka.txt
notatka
$ docker restart backend
backend
$ docker exec backend cat /tmp/notatka.txt
notatka
$ docker rm -f backend
backend
$ docker run -d --name backend --network breach-net -p 5000:5000 -v ./data/leaked-sha1.txt:/app/data/leaked-sha1.txt:ro breach-checker-backend:v2
949b772ee4bdd8f844013d62fb605db0efa72dc10b6baf617eb864a1e8370da4
$ docker exec backend cat /tmp/notatka.txt
cat: /tmp/notatka.txt: No such file or directory

Wolumen:

$ docker run --rm -v breach-dane:/dane alpine sh -c "date >> /dane/historia.txt"
$ docker run --rm -v breach-dane:/dane alpine sh -c "date >> /dane/historia.txt; cat /dane/historia.txt"
Thu Oct 29 14:02:25 UTC 2026
Thu Oct 29 14:02:55 UTC 2026


dlaczego plik w /tmp przetrwał restart, ale nie rm?
Poniewaz warstwa zapisywalna kontenera, istnieje wraz z kontenerem. Usuniecie kontenera usuwa rowniez warstwe zapisywalna,
dlatego tez plik w /tmp nie przetrwal rm. Natomiast przetrwal restart, wlasnie dzieki tej wartswie. Zapisuje ona wszystkie modyfikacje plikow kontenera.

dlaczego historia.txt przetrwała, choć oba kontenery zostały usunięte?
Poniewaz historia.txt jest zapisana w wolumenie, a wolumeny sa trwale -> nie znikaja wraz z kontenerem, tylko gdy ktos usunie je intencjonalnie.

czy lista wycieków przetrwałaby docker rm i dlaczego?
Tak, lista wyciekow przetrwalaby (i juz pare razy przetrwala) docker rm, poniewaz kontener widzi ja za pomoca bind mount'a.
Lista w kontenrze to "podlaczony" plik z naszego dysku, zatem wraz z docker rm, jest usuwana(jak cala zawartosc kontenera), ale po ponownym odpaleniu kontenera znow ja "wgrywamy" do kontenera, za pomoca bind mount'a.
