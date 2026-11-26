1.
$ docker compose exec backend pytest -v
=========================================================== test session starts ===========================================================
platform linux -- Python 3.12.16, pytest-8.4.2, pluggy-1.7.0 -- /usr/local/bin/python3.12
cachedir: .pytest_cache
rootdir: /app
collected 7 items

tests/test_check.py::test_leaked_hash_is_found PASSED                                                                               [ 14%]
tests/test_check.py::test_unknown_hash_is_not_found PASSED                                                                          [ 28%]
tests/test_check.py::test_missing_hash_field PASSED                                                                                 [ 42%]
tests/test_check.py::test_plaintext_password_is_rejected PASSED                                                                     [ 57%]
tests/test_check.py::test_hash_in_uppercase PASSED                                                                                  [ 71%]
tests/test_check.py::test_content_is_not_json PASSED                                                                                [ 85%]
tests/test_check.py::test_characters_outside_hex_range PASSED                                                                       [100%]

============================================================ 7 passed in 0.05s ============================================================

$ docker compose exec backend pytest -v
=========================================================== test session starts ===========================================================
platform linux -- Python 3.12.16, pytest-8.4.2, pluggy-1.7.0 -- /usr/local/bin/python3.12
cachedir: .pytest_cache
rootdir: /app
collected 7 items

tests/test_check.py::test_leaked_hash_is_found PASSED                                                                               [ 14%]
tests/test_check.py::test_unknown_hash_is_not_found PASSED                                                                          [ 28%]
tests/test_check.py::test_missing_hash_field PASSED                                                                                 [ 42%]
tests/test_check.py::test_plaintext_password_is_rejected PASSED                                                                     [ 57%]
tests/test_check.py::test_hash_in_uppercase FAILED                                                                                  [ 71%]
tests/test_check.py::test_content_is_not_json PASSED                                                                                [ 85%]
tests/test_check.py::test_characters_outside_hex_range PASSED                                                                       [100%]

================================================================ FAILURES =================================================================
_________________________________________________________ test_hash_in_uppercase __________________________________________________________

client = <FlaskClient <Flask 'app'>>

    def test_hash_in_uppercase(client):
        response = client.post("/check", json={"hash": LEAKED.upper()})
>       assert response.status_code == 200
E       assert 400 == 200
E        +  where 400 = <WrapperTestResponse streamed [400 BAD REQUEST]>.status_code

tests/test_check.py:27: AssertionError
========================================================= short test summary info =========================================================
FAILED tests/test_check.py::test_hash_in_uppercase - assert 400 == 200
======================================================= 1 failed, 6 passed in 0.08s =======================================================



dlaczego testy z zajęć nie wykryły usunięcia .lower()?
Testy z zajęć nie wykryły usunięcia .lower(), ponieważ go nie sprawdzały czy .lower() jest w app.py.

2.
$ curl -s -o blad.html -w "HTTP %{http_code}\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"7c4a8d09ca3762af61e59520943dc26494f8941b"}'
HTTP 500

$ docker compose ps -a
NAME                        IMAGE                                                                     COMMAND                  SERVICE    CREATED          STATUS                              PORTS
breach-checker-backend-1    breach-checker-backend                                                    "flask --app app run…"   backend    51 minutes ago   Exited (1) Less than a second ago
breach-checker-db-1         postgres:16-alpine                                                        "docker-entrypoint.s…"   db         57 minutes ago   Exited (0) 45 seconds ago
breach-checker-frontend-1   sha256:79404928c850ad5970818271b48a6b5163b536e727e836dc7fe7fed2bd438519   "/docker-entrypoint.…"   frontend   57 minutes ago   Up 57 minutes                       0.0.0.0:8080->80/tcp, [::]:8080->80/tcp

$ docker inspect --format '{{.State.Status}} {{.State.ExitCode}}' breach-checker-backend-1
exited 1

Q: co zawierał blad.html i dlaczego taka odpowiedź na serwerze produkcyjnym byłaby problemem bezpieczeństwa?
A: blad.html zawieral komunikaty o bledach, ktore wynikaly z informacji ponizej, backend nie mogl sie polaczyc z baza(przetlumaczyc jej nazwy), bo ta byla wylaczona. Taka odpowiedz na serwerze produkcyjnym
bylaby problemem bezpieczenstwa, poniewaz potencjalni "wrogowie" dowiedzieli by sie o czesci architektury serwera.
psycopg2.OperationalError: could not translate host name "db" to address: Name or service not known


3.
curl http://localhost:8080/nginx.conf
server {
    listen 80;

    # Pliki strony (index.html, style.css, script.js)
    location / {
        root /usr/share/nginx/html;
        index index.html;
    }

    # Wszystko pod /api/ nginx przekazuje do usługi backend w sieci Compose
    location /api/ {
        proxy_pass http://backend:5000/;
    }
}


curl -I http://localhost:8080/nginx.conf
HTTP/1.1 404 Not Found
Server: nginx/1.31.6
Date: Fri, 13 Nov 2026 09:09:07 GMT
Content-Type: text/html
Content-Length: 153
Connection: keep-alive

Q: dlaczego obraz produkcyjny frontendu nie ma tego problemu (wskazówka: frontend/Dockerfile)?
A: Ponieważ w docker-composie produkcyjnym nie ma bind mount'a frontendu. Natomiast w frontendowym Dockerfile'u jest taka linijka:
COPY index.html style.css script.js /usr/share/nginx/html/ -> kopiuje ona pliki odpowiadajace za dzialanie frontendu do odpowiedniego katalogu w kontenerze, przez co nie potrzebujemy bind mounta.
Q: dlaczego montowanie całego katalogu projektu do katalogu serwowanego przez serwer WWW jest ryzykowne.
A: poniewaz klienci serwera WWW mogą obejrzeć/pobrać pliki, które sa w katalogu projektu, mimo iz nie powinni byc w stanie tego robic,
