1.
PS C:\Users\Student\ts\breach-checker> docker stats --no-stream --format "{{.Name}} {{.MemUsage}}"
k8s_db_db-9c8d7b548-t8wvm_default_b60d87ea-07c5-43d2-a434-1bcc0bfb0903_0 20.57MiB / 15.29GiB
k8s_backend_backend-6486f476f-5jdvs_default_63822acd-5226-4e13-952e-54fcc6c5af58_0 71.72MiB / 15.29GiB
k8s_backend_backend-6486f476f-xrx95_default_4cf42d64-12d3-4c6d-8379-9e8371398c07_0 71.71MiB / 15.29GiB
k8s_redis_redis-64b9d7575c-lw89q_default_6f0cfeb9-8436-43bc-b271-c9f45a4df73d_0 7.98MiB / 15.29GiB
k8s_log_log-746d554649-8jp2n_default_dbd81199-0fc2-47a0-9cab-3488d7ca537c_0 42.95MiB / 15.29GiB
k8s_frontend_frontend-58c86c6476-49npm_default_b1526a6d-af46-4146-a86c-c2ec95c25857_0 16.96MiB / 15.29GiB


PS C:\Users\Student\ts\breach-checker> docker stats --no-stream --format "{{.Name}} {{.MemUsage}}"
k8s_backend_backend-fbdf754fc-pdzdh_default_defa790f-768a-4390-a5be-c31eeafc8523_0 70.7MiB / 128MiB
k8s_backend_backend-fbdf754fc-d4cjw_default_479c80e8-2ac5-4488-8c7b-dd39622b7f0f_1 70.68MiB / 128MiB
k8s_db_db-c9ddd5d5c-tt7rq_default_4af4cc7d-5f83-4f7c-924c-99104f7e66f0_0 19.49MiB / 256MiB
k8s_redis_redis-74545f776b-tjqxl_default_7d19e6c4-24f1-4b9c-b235-68c3970754cf_0 6.172MiB / 64MiB
k8s_log_log-79d4558b86-sqwcm_default_a5a6d872-5b2c-4ce3-b503-20635aaf5cda_0 31.86MiB / 64MiB
k8s_frontend_frontend-7d77bcd6db-dssg8_default_ef41d0cc-88cc-44dd-964b-a5b7b48daedf_0 15.19MiB / 32MiB

PS C:\Users\Student\ts\breach-checker> kubectl get pods -l app=log -w 
NAME                   READY   STATUS      RESTARTS      AGE
log-5b8f66b855-9rv2x   0/1     OOMKilled   2 (16s ago)   18s
log-5b8f66b855-9rv2x   0/1     CrashLoopBackOff   2 (20s ago)   37s
log-5b8f66b855-9rv2x   1/1     Running            3 (21s ago)   38s
log-5b8f66b855-9rv2x   0/1     OOMKilled          3 (21s ago)   38s
log-5b8f66b855-9rv2x   0/1     CrashLoopBackOff   3 (58s ago)   96s
log-5b8f66b855-9rv2x   1/1     Running            4 (59s ago)   97s
log-5b8f66b855-9rv2x   0/1     OOMKilled          4 (59s ago)   97s

 Last State:     Terminated
      Reason:       OOMKilled
      Exit Code:    137
      Started:      Fri, 18 Dec 2026 14:28:51 +0100
      Finished:     Fri, 18 Dec 2026 14:28:51 +0100

curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}

Q: czym różnią się requests i limits?

Q: co oznacza kod wyjścia 137?

Q: co się dzieje po przekroczeniu limitu procesora (a nie pamięci)?

Q: dlaczego strona działała, choć usługa log co chwilę padała?

2.

    Liveness:   tcp-socket :5432 delay=0s timeout=1s period=10s #success=1 #failure=3
    Readiness:  exec [sh -c pg_isready -h localhost -U "$POSTGRES_USER" -d "$POSTGRES_DB"] delay=0s timeout=3s period=5s #success=1 #failure=3

PS C:\Users\Student\ts\breach-checker> kubectl get pods -w
NAME                        READY   STATUS             RESTARTS     AGE
backend-fbdf754fc-v2m7d     0/1     CrashLoopBackOff   1 (2s ago)   6s
backend-fbdf754fc-wcz4r     0/1     CrashLoopBackOff   1 (2s ago)   6s
db-854dc6fd6c-ccjtb         1/1     Running            0            6s
frontend-7d77bcd6db-qhqgz   1/1     Running            0            6s
log-75986685bd-dk854        1/1     Running            0            6s
redis-74545f776b-jvclj      1/1     Running            0            6s
backend-fbdf754fc-v2m7d     0/1     Running            2 (11s ago)   15s
backend-fbdf754fc-wcz4r     0/1     Running            2 (11s ago)   15s
backend-fbdf754fc-v2m7d     1/1     Running            2 (11s ago)   15s
backend-fbdf754fc-wcz4r     1/1     Running            2 (11s ago)   15s

PS C:\Users\Student\ts\breach-checker> '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}' | curl.exe -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '@-'
{"found":false}

PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/db -- psql -U breach -d breachdb -c "SELECT count(*) FROM leaked_hashes;"
 count 
-------
    89
(1 row)

Q: dlaczego backend był restartowany, choć baza ma sondę readiness (czy readiness bazy sprawia, że backend czeka?)

Q: dlaczego dane dodane w trakcie zajęć zniknęły, choć baza ma PVC?

Q: jak można by je(dane) chronić przed kubectl delete -f k8s/ (dwa sposoby).

3.




Q: dlaczego po apply ConfigMap backend miał nadal starą wartość?

Q: co robi rollout restart (czy zmienia obraz, czy tworzy nową rewizję?)

Q: dlaczego odpowiedź trwała około sekundy dłużej niż zwykle?