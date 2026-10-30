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
