13.11.2026

Trivy: aquasec/trivy:0.76.0 

Obraz                          | HIGH | CRITICAL | HIGH --ignore-unfixed | CRITICAL --ignore-unfixed |
breach-checker-frontend:prod   |   3  |     0    |           3           |             0             |
breach-checker-backend:prod    |  49  |     0    |           2           |             0             |
breach-checker-frontend:przed  |  xx  |     x    |           x           |             x             |
breach-checker-backend:dev     |  xx  |     x    |           x           |             x             |

Uwaga: tabelke uzupelnialem w domu a nie mam tu frontend:przed

Q: co zrobiono (multi-stage, --pull)?
A: Przebudowano oba obrazy produkcyjne z docker build --pull, aby pobrac najnowsze dostepne wersje obrazow bazowych. 
Frontend zostal zaktualizowany z 3.24.2 do 3.24.4 (alpine), co zmniejszylo liczbe wykrytych podatnosci. Zastosowano rowniez 
multi-stage, dzieki czemu pakiety i narzedzia wykorzystywane na etapie budowania nie sa dolaczane do kontenerow, 
co ogranicza ich powierzchnie ataku.

Q: czego nie da się dziś naprawić i dlaczego? 
A: W przypadku backendu obraz bazowy nadal korzysta z debiania 13.7, do ktorego sa dostepne poprawaki. Mozna poszukac nowego - 
zpatchowanego obrazu bazowego. Niektore podatnosci nie sa zalatane bo nowsze obrazy nie zawieraja paczek z patchami lub niektore jeszcze nie maja patchy.

Q: kiedy skan zostanie powtórzony?
A: za 2 tygodnie
