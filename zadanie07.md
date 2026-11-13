1.
Z --ignore-unfixed:

breach-checker-backend:prod (debian 13.7)
Total: 2 (HIGH: 2, CRITICAL: 0)

breach-checker-frontend:prod (alpine 3.24.4)
Total: 3 (HIGH: 3, CRITICAL: 0)



Bez --ignore-unfixed:

breach-checker-backend:prod (debian 13.7)
Total: 49 (HIGH: 49, CRITICAL: 0)

breach-checker-frontend:prod (alpine 3.24.4)
Total: 3 (HIGH: 3, CRITICAL: 0)


Q: Czy --pull zmienił wynik i dlaczego dla jednego obrazu bardziej niż dla drugiego.
A: Poniważ backend:dev używa tego samego obrazu co backend:prod (debian 13.7), dlatego tu liczba się nie zmieniła.
Natomiast frontend:przed używał alpine 3.24.2, a frontend:prod alpine 3.24.4, jest to nowsza wersja alpine'a,
która ma załatane większość błedów, które występowały w 3.24.2

2.

backend-1  | FileNotFoundError: [Errno 2] No usable temporary directory found in ['/tmp', '/var/tmp', '/usr/tmp', '/app']

docker compose exec backend touch /etc/test
touch: cannot touch '/etc/test': Read-only file system
docker compose exec backend touch /tmp/test
brak odpowiedzi -> plik utworzony
docker compose exec backend grep CapEff /proc/1/status
CapEff: 0000000000000000

przed czym chroni każde z trzech ustawień i czym read_only różni się od USER appuser z zajęć.

