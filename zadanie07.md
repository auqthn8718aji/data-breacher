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


Q: Czy --pull zmienił wynik i dlaczego dla jednego obrazu bardziej niż dla drugiego?
A: Poniważ backend:dev używa tego samego obrazu co backend:prod (debian 13.7), dlatego tu liczba się nie zmieniła.
Natomiast frontend:przed używał alpine 3.24.2, a frontend:prod alpine 3.24.4, jest to nowsza wersja alpine'a,
która ma załatane większość błedów, które występowały w 3.24.2. W 3.24.4 jest duzo mniej podatnosci niz w 3.24.2.

2.

backend-1  | FileNotFoundError: [Errno 2] No usable temporary directory found in ['/tmp', '/var/tmp', '/usr/tmp', '/app']

docker compose exec backend touch /etc/test
touch: cannot touch '/etc/test': Read-only file system
docker compose exec backend touch /tmp/test
brak odpowiedzi -> plik utworzony
docker compose exec backend grep CapEff /proc/1/status
CapEff: 0000000000000000


rootdir: /app
collected 7 items

tests/test_check.py .......                                                                                                  [100%]

========================================================= warnings summary =========================================================
../usr/local/lib/python3.12/site-packages/_pytest/cacheprovider.py:475
  /usr/local/lib/python3.12/site-packages/_pytest/cacheprovider.py:475: PytestCacheWarning: could not create cache path /app/.pytest_cache/v/cache/nodeids: [Errno 13] Permission denied: '/app/pytest-cache-files-t67e_xvm'
    config.cache.set("cache/nodeids", sorted(self.cached_nodeids))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=================================================== 7 passed, 1 warning in 0.06s ===================================================


Q: przed czym chroni każde z trzech ustawień i czym read_only różni się od USER appuser z zajęć?
read_only: true - kontener nie moze modyfikowac zadnych plikow, system plikow tylko do odczytu, potencjalny atakujacy nie moze zmienic dzialania kontenera - usunac plikow lub ich zmodyfikowac

cap_drop: ALL - odbiera kontenerowi wszystkie dodatkowe uprawnienia kernela, ograniczajac mozlwosc wykonywania niebezpiecznych operacji systemowo/hardware'owych

security_opt: no-new-privileges - blokuje mozliwosc zdobycia wyzszych uprawnien przez proces

Roznica pomiedzy read-only, a USER appuser jest taka, ze read-only blokuje zapis do systemu plikow, a USER appuser 
uruchamia proces jako zwykly uzytkownik zamiast roota.


3.

$ docker history sekret-demo:plik
IMAGE          CREATED          CREATED BY                                      SIZE      COMMENT
44f8e47b203b   12 seconds ago   RUN /bin/sh -c rm /tmp/klucz.txt # buildkit     8.19kB    buildkit.dockerfile.v0
<missing>      12 seconds ago   RUN /bin/sh -c test -s /tmp/klucz.txt && ech…   4.1kB     buildkit.dockerfile.v0
<missing>      13 seconds ago   COPY klucz.txt /tmp/klucz.txt # buildkit        12.3kB    buildkit.dockerfile.v0

$ for f in obraz/blobs/sha256/*; do tar -tf "$f" 2>/dev/null | grep -qx 'tmp/klucz.txt' && tar -xOf "$f" tmp/klucz.txt; done
tajny-klucz-teofil

Q: Dlaczego RUN rm nie usunął sekretu z obrazu i jak należało przekazać ten klucz?
A: RUN rm nie usunelo sekretu z obrazu, poniewaz kazda instrukcja RUN tworzy osobna warstwe, a usuniecie pliku w kolejnej 
warstwie nie usuwa jego zawartosci z wczesniejszej warstwy utworzonej przez COPY.
Mysle, ze sekret powinnien zostac przekazany przez zmienne srodowiskowe.
