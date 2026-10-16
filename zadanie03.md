\$ docker inspect --format '{{json .Config.Labels}}' teofil-frontend:v1
{"autor":"Teofil Stefko","data":"2026-10-16","maintainer":"imie.nazwisko@example.com"}

$ docker history teofil-frontend:v1
IMAGE          CREATED          CREATED BY                                      SIZE      COMMENT
3f48bbb42638   2 minutes ago    EXPOSE [80/tcp]                                 0B        buildkit.dockerfile.v0
<missing>      2 minutes ago    RUN /bin/sh -c htmlhint /usr/share/nginx/htm…   4.1kB     buildkit.dockerfile.v0
<missing>      2 minutes ago    COPY . /usr/share/nginx/html # buildkit         32.8kB    buildkit.dockerfile.v0
<missing>      35 minutes ago   RUN /bin/sh -c apk add --no-cache nodejs npm…   102MB     buildkit.dockerfile.v0
<missing>      35 minutes ago   LABEL maintainer=imie.nazwisko@example.com a…   0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      RUN /bin/sh -c set -x     && apkArch="$(cat …   52.4MB    buildkit.dockerfile.v0
<missing>      3 weeks ago      ENV ACME_VERSION=0.4.1                          0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      ENV NJS_RELEASE=1                               0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      ENV NJS_VERSION=1.0.1                           0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      CMD ["nginx" "-g" "daemon off;"]                0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      STOPSIGNAL SIGQUIT                              0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      EXPOSE map[80/tcp:{}]                           0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      ENTRYPOINT ["/docker-entrypoint.sh"]            0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      COPY 30-tune-worker-processes.sh /docker-ent…   16.4kB    buildkit.dockerfile.v0
<missing>      3 weeks ago      COPY 20-envsubst-on-templates.sh /docker-ent…   12.3kB    buildkit.dockerfile.v0
<missing>      3 weeks ago      COPY 15-local-resolvers.envsh /docker-entryp…   12.3kB    buildkit.dockerfile.v0
<missing>      3 weeks ago      COPY 10-listen-on-ipv6-by-default.sh /docker…   12.3kB    buildkit.dockerfile.v0
<missing>      3 weeks ago      COPY docker-entrypoint.sh / # buildkit          8.19kB    buildkit.dockerfile.v0
<missing>      3 weeks ago      RUN /bin/sh -c set -x     && addgroup -g 101…   5.72MB    buildkit.dockerfile.v0
<missing>      3 weeks ago      ENV DYNPKG_RELEASE=1                            0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      ENV PKG_RELEASE=1                               0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      ENV NGINX_VERSION=1.31.6                        0B        buildkit.dockerfile.v0
<missing>      3 weeks ago      LABEL maintainer=NGINX Docker Maintainers <d…   0B        buildkit.dockerfile.v0
<missing>      4 weeks ago      CMD ["/bin/sh"]                                 0B        buildkit.dockerfile.v0
<missing>      4 weeks ago      ADD alpine-minirootfs-3.24.2-x86_64.tar.gz /…   9.08MB    buildkit.dockerfile.v0

które warstwy pochodzą z obrazu bazowego, które z Twojego Dockerfile?
z mojego Dockerfile pochodzi 5 ostatnich warstw - 3 z obrazu ktory zostal zbudowany z modyfikowanego przeze mnie Dockerfile "2 minutes ago" (dodanie do LABEL'a), 2 z Dockerfile'a stworzonego podczas laba

dlaczego niektóre mają rozmiar 0B?


dlaczego widać tylko Twoją wartość maintainer?
poniewaz tworze obraz z wlasnego Dockerfile'a - jest to obraz inny/rozny od nginx:alpine, dlatego przy tym obrazie widac mojego maintainer'a

build.txt kontener1:
Fri Oct 16 12:46:14 UTC 2026

build.txt kontener2:
Fri Oct 16 12:46:14 UTC 2026

$ docker ps
CONTAINER ID   IMAGE                    COMMAND                  CREATED         STATUS         PORTS                                     NAMES
83910a377965   teofil-frontend:latest   "/docker-entrypoint.…"   2 minutes ago   Up 2 minutes   0.0.0.0:8081->80/tcp, [::]:8081->80/tcp   frontend2
d065e9ad90d9   teofil-frontend:latest   "/docker-entrypoint.…"   2 minutes ago   Up 2 minutes   0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   frontend

$ docker history --format "{{.ID}}: {{.CreatedAt}} {{.CreatedBy}}" teofil-frontend:latest
dcc99c8673bd: 2026-10-16T14:46:14+02:00 EXPOSE [80/tcp]
<missing>: 2026-10-16T14:46:14+02:00 RUN /bin/sh -c htmlhint /usr/share/nginx/htm…
<missing>: 2026-10-16T14:46:14+02:00 RUN /bin/sh -c date > /usr/share/nginx/html/…
<missing>: 2026-10-16T14:33:28+02:00 COPY . /usr/share/nginx/html # buildkit

dlaczego czas w build.txt jest taki sam w obu kontenerach i nie jest to czas ich uruchomienia?
jest to czas utworzenia obrazu - nie kontenera
