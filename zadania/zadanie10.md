1.
PS C:\Users\Student\ts\breach-checker> kubectl get pods 
NAME                        READY   STATUS    RESTARTS      AGE
backend-fd448cb59-j8hzv     0/1     Error     2 (39s ago)   40s
backend-fd448cb59-l2s58     0/1     Error     3 (26s ago)   39s

mozliwe ze nie mialem nowych podow przez wylaczony containerd? nie jestem pewny, ale moze to jest przyczyna

Errory:

  File "/usr/local/lib/python3.12/site-packages/gunicorn/workers/base.py", line 66, in __init__
    self.tmp = WorkerTmp(cfg)
               ^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/site-packages/gunicorn/workers/workertmp.py", line 23, in __init__
    fd, name = tempfile.mkstemp(prefix="wgunicorn-", dir=fdir)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/tempfile.py", line 127, in _sanitize_params
    dir = gettempdir()
          ^^^^^^^^^^^^
  File "/usr/local/lib/python3.12/tempfile.py", line 362, in _gettempdir
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No usable temporary directory found in ['/tmp', '/var/tmp', '/usr/tmp', '/app']


PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- id
uid=999(appuser) gid=999(appuser) groups=999(appuser)
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- touch /etc/test
touch: cannot touch '/etc/test': Read-only file system
command terminated with exit code 1
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- touch /tmp/test
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/backend -- grep CapEff /proc/1/status
CapEff: 0000000000000000
PS C:\Users\Student\ts\breach-checker> kubectl exec deploy/log -- touch /app/test
touch: cannot touch '/app/test': Read-only file system
command terminated with exit code 1
PS C:\Users\Student\ts\breach-checker> 

Q: który klucz z docker-compose.yml odpowiada któremu polu w manifeście?
read_only: true -> readOnlyRootFilesystem: true, cap_drop: [ALL] -> capabilities: drop: ["ALL"], security_opt: no-new-privileges:true -> allowPrivilegeEscalation: false. tmpfs: /tmp -> volumeMounts z /tmp plus volumes z emptyDir.

Q: dlaczego strona działała, choć nowy Pod się nie uruchamiał (co Deployment robi ze starymi Podami przy zmianie wzoru Poda)?
Deployment przy zmianie wzoru Poda robi rolling update, czyli tworzy nowy ReplicaSet, a stare Pody usuwa dopiero wtedy, gdy nowe sa Ready. Nowe Pody nigdy nie zostaly Ready, wiec stare caly czas dzialaly i obslugiwaly ruch.

Q: co oznacza CapEff: 0000000000000000?
To maska efektywnych uprawnien jadra (effective capabilities) procesu i same zera oznaczaja, ze proces nie ma zadnych. Czyli drop: ["ALL"] zadzialalo.


2.
$ curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":false}
$ kubectl exec deploy/db -- psql -U breach -d breachdb -c "INSERT INTO leaked_hashes VALUES ('bc45408273d7e1914b741c3407b0b559764f7876');"
INSERT 0 1
$ curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":false}
$ kubectl exec deploy/redis -- redis-cli DEL bc45408273d7e1914b741c3407b0b559764f7876
1
$ curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}
$ kubectl delete pod -l app=db
pod "db-99dccd974-rs9tn" deleted from default namespace
$ curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}
$ kubectl exec deploy/db -- psql -U breach -d breachdb -c "SELECT count(*) FROM leaked_hashes;"
 count 
-------
    89
(1 row)
$ kubectl logs -l app=backend --prefix --tail 5
[pod/backend-5c8dcc7c75-5zxt7/backend] check: hash=bc454... cache=miss
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=bc454... cache=hit
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=bc454... cache=miss
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=bc454... cache=hit
$ kubectl exec deploy/redis -- redis-cli DEL bc45408273d7e1914b741c3407b0b559764f7876
1
$ curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":false}



Q: dlaczego po usunięciu Poda bazy backend nadal odpowiadał true, choć skrótu w bazie już nie było?
Backend wzial odpowiedz z Redisa (cache=hit w logach) i w ogole nie pytal bazy. Cache dalej trzymal stary wynik, choc w bazie skrotu juz nie bylo.

Q: co się stało z danymi bazy i dlaczego init.sql wykonał się ponownie?
EmptyDir zostal usuniety razem z Podem, a nowy Pod dostal pusty katalog danych. Postgres uruchamia init.sql tylko przy pustym katalogu, wiec zaladowal sama probke INSERTa "Ala ma kota".

Q: czym ten wynik różni się od zachowania wolumenu pgdata w Compose po docker compose down i up?
Nazwany wolumen pgdata przetrwa docker compose down i up (chyba ze z -v). Dane razem z INSERT zostaja, a init.sql sie nie wykonuje.


3. 
$ kubectl exec deploy/frontend -- nslookup backend
Server:         10.96.0.10
Address:        10.96.0.10:53

Name:   backend.default.svc.cluster.local
Address: 10.98.105.121

** server can't find backend.svc.cluster.local: NXDOMAIN

** server can't find backend.cluster.local: NXDOMAIN


** server can't find backend.svc.cluster.local: NXDOMAIN

** server can't find backend.cluster.local: NXDOMAIN

command terminated with exit code 1

[pod/backend-5c8dcc7c75-5zxt7/backend] check: hash=bc454... cache=miss
[pod/backend-5c8dcc7c75-5zxt7/backend] check: hash=bc454... cache=miss
[pod/backend-5c8dcc7c75-5zxt7/backend] check: hash=f38cf... cache=miss
[pod/backend-5c8dcc7c75-5zxt7/backend] check: hash=d1564... cache=hit
[pod/backend-5c8dcc7c75-5zxt7/backend] check: hash=d1564... cache=hit
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=bc454... cache=hit
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=bc454... cache=hit
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=af0a5... cache=miss
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=c88ad... cache=miss
[pod/backend-5c8dcc7c75-jnwlf/backend] check: hash=d1564... cache=hit
[pod/backend-5c8dcc7c75-lgmwf/backend] W bazie jest 89 hashy
[pod/backend-5c8dcc7c75-lgmwf/backend] check: hash=dde93... cache=miss
[pod/backend-5c8dcc7c75-lgmwf/backend] check: hash=ab180... cache=miss
[pod/backend-5c8dcc7c75-lgmwf/backend] check: hash=c243e... cache=miss
[pod/backend-5c8dcc7c75-lgmwf/backend] check: hash=d1564... cache=miss

$ kubectl apply -f k8s/backend.yaml
deployment.apps/backend configured
service/backend unchanged
$ kubectl get pods -l app=backend
NAME                       READY   STATUS    RESTARTS      AGE
backend-5c8dcc7c75-5zxt7   1/1     Running   2 (28m ago)   29m
backend-5c8dcc7c75-jnwlf   1/1     Running   1 (28m ago)   29m

$ curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"7c4a8d09ca3762af61e59520943dc26494f8941b"}'
{"found":true}
 czas: 0.125477s

Q: ile adresów zwraca nslookup backend przy trzech replikach i czym różni się to od nslookup backend przy --scale backend=3 w Compose?
Nslookup backend zwraca jeden adres, czyli ClusterIP Service, niezaleznie od liczby replik. W Compose przy --scale backend=3 dostaje 3 adresy, po jednym na kontener.

Q: dlaczego frontendu nie trzeba było restartować, żeby ruch trafiał do nowej repliki?
Frontend zawsze laczy sie z tym samym ClusterIP. Kubernetes sam dopisuje nowy Pod do endpointow Service, a kube-proxy rozklada ruch na wszystkie repliki.

Q: dlaczego apply zmienił liczbę replik i co jest źródłem prawdy o stanie pożądanym?
Kubectl scale zmienil tylko stan w klastrze, a apply przywrocil wartosc replicas z pliku k8s/backend.yaml. Zrodlem prawdy o stanie pozadanym jest manifest.

Q: dlaczego zatrzymana usługa log spowolniła odpowiedź w Kubernetesie znacznie mniej niż zatrzymana (docker compose stop log) w Compose (wskazówka: czy nazwa log zniknęła z DNS klastra)?
W Kubernetesie Service log nadal istnieje i nazwa dalej sie rozwiazuje na ClusterIP, tylko bez endpointow, wiec polaczenie od razu dostaje odmowe. W Compose zatrzymany kontener znika z DNS i backend czeka na timeout rozwiazywania nazwy.