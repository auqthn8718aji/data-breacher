1.
run z bledem:
https://github.com/auqthn8718aji/data-breacher/actions/runs/45838799317

0.174    /site/index.html
0.174       L14 |        Breach Checker</h1>
0.174                                  ^ Tag must be paired, no start tag: [ </h1> ] (tag-pair)

ERROR: failed to build: failed to solve: process "/bin/sh -c htmlhint index.html" did not complete successfully: exit code: 1

poprawiony run:
https://github.com/auqthn8718aji/data-breacher/actions/runs/45839581146

Q: dlaczego w tym zielonym uruchomieniu weryfikacja sprawdza obrazy, które trafią na produkcję, 
a we wcześniejszej wersji pipeline'u tylko jeden z nich?

A: Poniewaz wczesniej mielismy jedynie joba, ktory sprawdza tylko backend, a w tym zadaniu dodalismy jego frontendowego odpowiednika,
dlatego teraz sprawdzane sa 2.

2.
run z bledem:
https://github.com/auqthn8718aji/data-breacher/actions/runs/45850505447

poprawny run:
https://github.com/auqthn8718aji/data-breacher/actions/runs/45851305741

Q: na co wskazywał latest backendu po nieudanym uruchomieniu?
A: Na poprzedni poprawny obraz. Poprawny, czyli ten dla ktorego CI przeszlo pomyslnie. Dlatego ze latest zostal tam ustawiony
na wczesniejszym runie, a promote po nieudanym uruchomieniu nie ustawil latest na ostatniej wersji obrazu.

Q: dlaczego to ważne dla kogoś, kto pobiera obraz bez podawania tagu?
A: Bez podawania tagu docker sam dodaje deafultowy tag, ktorym jest latest - dlatego wazne, by latest zawsze dzialal, bo
wiele ludzi nie podaje tagu - dla wygody.

3.

$ docker logout ghcr.io
Removing login credentials for ghcr.io
$ docker pull ghcr.io/auqthn8718aji/breach-checker-backend:latest
latest: Pulling from auqthn8718aji/breach-checker-backend
ea7abb1f1654: Pull complete
30cf67d7101c: Pull complete
1a64fba7d7e6: Pull complete
b72f01ee3a51: Pull complete
dc281a6532fb: Pull complete
e3e428093f5e: Pull complete
91de5dbf07f2: Pull complete
83a14706aa6d: Pull complete
286d8c291daa: Pull complete
Digest: sha256:43e6d936a5034819678bf99887e87d8299359e047cd3997a91eee632217e2182
Status: Downloaded newer image for ghcr.io/auqthn8718aji/breach-checker-backend:latest
ghcr.io/auqthn8718aji/breach-checker-backend:latest
$ docker pull ghcr.io/auqthn8718aji/breach-checker-backend:aad4b62a3737fe54a1c332046f699e326764cdc3
aad4b62a3737fe54a1c332046f699e326764cdc3: Pulling from auqthn8718aji/breach-checker-backend
Digest: sha256:9637eecd938730b950e7fb19c1b7058dad15f510eefd0f99551a9296d1420a47
Status: Downloaded newer image for ghcr.io/auqthn8718aji/breach-checker-backend:aad4b62a3737fe54a1c332046f699e326764cdc3
ghcr.io/auqthn8718aji/breach-checker-backend:aad4b62a3737fe54a1c332046f699e326764cdc3
$ docker images --digests ghcr.io/auqthn8718aji/breach-checker-backend
REPOSITORY                                     TAG                                        DIGEST                                                                    IMAGE ID       CREATED          SIZE
ghcr.io/auqthn8718aji/breach-checker-backend   aad4b62a3737fe54a1c332046f699e326764cdc3   sha256:9637eecd938730b950e7fb19c1b7058dad15f510eefd0f99551a9296d1420a47   9637eecd9387   42 minutes ago   212MB
ghcr.io/auqthn8718aji/breach-checker-backend   latest                                     sha256:43e6d936a5034819678bf99887e87d8299359e047cd3997a91eee632217e2182   43e6d936a503   42 minutes ago   212MB
$ docker push ghcr.io/auqthn8718aji/breach-checker-backend:latest
The push refers to repository [ghcr.io/auqthn8718aji/breach-checker-backend]
83a14706aa6d: Layer already exists
286d8c291daa: Layer already exists
30cf67d7101c: Layer already exists
e3e428093f5e: Layer already exists
dc281a6532fb: Layer already exists
b72f01ee3a51: Layer already exists
91de5dbf07f2: Layer already exists
ea7abb1f1654: Layer already exists
1a64fba7d7e6: Layer already exists
latest: digest: sha256:43e6d936a5034819678bf99887e87d8299359e047cd3997a91eee632217e2182 size: 403
$ docker tag ghcr.io/auqthn8718aji/breach-checker-backend:latest ghcr.io/auqthn8718aji/breach-checker-backend:test-bez-tokenu
$ docker push ghcr.io/auqthn8718aji/breach-checker-backend:test-bez-tokenu
The push refers to repository [ghcr.io/auqthn8718aji/breach-checker-backend]
83a14706aa6d: Layer already exists
e3e428093f5e: Layer already exists
286d8c291daa: Layer already exists
30cf67d7101c: Layer already exists
b72f01ee3a51: Layer already exists
dc281a6532fb: Layer already exists
1a64fba7d7e6: Layer already exists
91de5dbf07f2: Layer already exists
ea7abb1f1654: Layer already exists
error from registry: unauthenticated: User cannot be authenticated with the token provided.


Q: co pokazują digesty obu tagów, dlaczego pull zadziałał, a push nie i do czego służył token z zakresem write:packages w kroku 1?
A: Digesty latest (sha256:43e6...) i tagu commita (sha256:9637...) są różne, mimo że pull drugiego tagu nie pobrał żadnych nowych warstw. 
Oba tagi współdzielą więc warstwy i różnią się manifestem, który powstał przy nadawaniu latest w jobie promote. Pull zadziałał bez logowania, 
bo pakiet jest publiczny, a odczyt publicznego pakietu nie wymaga tokenu. Push latest niczego nie zapisał, bo taki manifest już był w rejestrze, 
a push nowego tagu został odrzucony, ponieważ zapis wymaga tokenu. Token z zakresem write:packages w kroku 1 służył do zapisu obrazów.
