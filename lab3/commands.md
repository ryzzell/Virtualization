# Лабораторна 3 — журнал команд (варіант 3, префікс andrii, Docker Hub 14122005)

Команди виконано на хості Windows 11 (Docker Desktop). Нижче — реальний вивід.


### 3.1 Підготовка


## `docker --version`

```
Docker version 29.10.2, build 57d3ebd
```


## `docker info | Select-Object -First 25`

```
Client: Docker Engine - Community
 Version:    29.10.2
 Context:    desktop-linux
 Debug Mode: false
 Plugins:
  agent: Docker AI Agent Runner (Docker Inc.)
    Version:  v1.170.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-agent.exe
  ai: Docker AI Agent - Ask Gordon (Docker Inc.)
    Version:  v1.34.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-ai.exe
  buildx: Docker Buildx (Docker Inc.)
    Version:  v0.39.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-buildx.exe
  compose: Docker Compose (Docker Inc.)
    Version:  v5.8.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-compose.exe
  debug: Get a shell into any image or container (Docker Inc.)
    Version:  0.49.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-debug.exe
  desktop: Docker Desktop commands (Docker Inc.)
    Version:  4.103.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-desktop.exe
  dhi: CLI for managing Docker Hardened Images (Docker Inc.)
    Version:  v1.0.0
```


### 3.3 Збірка та перевірка


## `docker build -t 14122005/ubuntu-lighttpd:1.0 .`

```
#0 building with "desktop-linux" instance using docker driver

#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 486B done
#1 DONE 0.0s

#2 [internal] load metadata for docker.io/library/ubuntu:24.04
#2 DONE 0.3s

#3 [internal] load .dockerignore
#3 transferring context: 80B done
#3 DONE 0.0s

#4 [internal] load build context
#4 transferring context: 32B done
#4 DONE 0.1s

#5 [1/3] FROM docker.io/library/ubuntu:24.04@sha256:b70dd3c4c01054b2d52f59986b17a9b070612a0a8eee1bc8a8dde885bd120e18
#5 resolve docker.io/library/ubuntu:24.04@sha256:b70dd3c4c01054b2d52f59986b17a9b070612a0a8eee1bc8a8dde885bd120e18
#5 resolve docker.io/library/ubuntu:24.04@sha256:b70dd3c4c01054b2d52f59986b17a9b070612a0a8eee1bc8a8dde885bd120e18 0.1s done
#5 DONE 0.1s

#6 [2/3] RUN apt-get update     && apt-get install -y --no-install-recommends lighttpd     && rm -rf /var/lib/apt/lists/*
#6 CACHED

#7 [3/3] COPY index.html /var/www/html/index.html
#7 CACHED

#8 exporting to image
#8 exporting layers done
#8 exporting manifest sha256:8f887ae2e9c6af2b738b9a3fa6dcbcd66cdb8377b6d1914cb678feb508f5e215 done
#8 exporting config sha256:60d76f4f03f8b0347609cc45dab06c4013cb21bfcf604a8a8f7dcc5de5670749 done
#8 exporting attestation manifest sha256:742cd08227f3f1aa74cfaa83045964b0ecf11590038d06b2ea887018e3b107dd
#8 exporting attestation manifest sha256:742cd08227f3f1aa74cfaa83045964b0ecf11590038d06b2ea887018e3b107dd 0.1s done
#8 exporting manifest list sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81 0.1s done
#8 naming to docker.io/14122005/ubuntu-lighttpd:1.0
#8 naming to docker.io/14122005/ubuntu-lighttpd:1.0 done
#8 unpacking to docker.io/14122005/ubuntu-lighttpd:1.0 0.0s done
#8 DONE 0.3s
```


## `docker images`

```
IMAGE                          ID             DISK USAGE   CONTENT SIZE   EXTRA
14122005/ubuntu-lighttpd:1.0   d639ac5e9135        120MB         30.3MB        
lab5-app:lab5-lutsenko         21bd97adb048        208MB         51.5MB        
mysql:8.4                      2eefa3710282        1.1GB          247MB        
postgres:17-alpine             84962f84a57f        439MB          121MB        
```


## `docker run -d -p 8080:80 --name andrii-web 14122005/ubuntu-lighttpd:1.0`

```
c53a45fad3b71eebd6562012adf9ad01777672cccd228c674163a68a575118bf
```


## `docker ps`

```
CONTAINER ID   IMAGE                          COMMAND                  CREATED         STATUS        PORTS                                     NAMES
c53a45fad3b7   14122005/ubuntu-lighttpd:1.0   "lighttpd -D -f /etc…"   2 seconds ago   Up 1 second   0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   andrii-web
```


## `curl -i http://localhost:8080`

```
HTTP/1.1 200 OK
Content-Type: text/html
ETag: "3101262248"
Last-Modified: Thu, 17 Dec 2026 16:00:32 GMT
Content-Length: 539
Accept-Ranges: bytes
Date: Fri, 18 Dec 2026 20:17:21 GMT
Server: lighttpd/1.4.74

<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <title>Лабораторна робота 3</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 3rem; }
    h1 { color: #10406f; }
  </style>
</head>
<body>
  <h1>Системи віртуалізації та контейнеризації</h1>
  <p>Лабораторна робота 3. Образ 1.0 (ubuntu:24.04 + lighttpd)</p>
  <p>Студент: Луценко Андрій</p>
  <p>Група: 6.F2.25-пі-с2, 2 курс</p>
</body>
</html>
```


## `docker history 14122005/ubuntu-lighttpd:1.0`

```
IMAGE          CREATED         CREATED BY                                      SIZE      COMMENT
d639ac5e9135   8 seconds ago   CMD ["lighttpd" "-D" "-f" "/etc/lighttpd/lig…   0B        buildkit.dockerfile.v0
<missing>      8 seconds ago   EXPOSE 80/tcp                                   0B        buildkit.dockerfile.v0
<missing>      8 seconds ago   COPY index.html /var/www/html/index.html # b…   20.5kB    buildkit.dockerfile.v0
<missing>      8 seconds ago   RUN /bin/sh -c apt-get update     && apt-get…   1.86MB    buildkit.dockerfile.v0
<missing>      8 seconds ago   LABEL org.opencontainers.image.authors=Луцен…   0B        buildkit.dockerfile.v0
<missing>      3 days ago      /bin/sh -c #(nop)  CMD ["/bin/bash"]            0B        
<missing>      3 days ago      /bin/sh -c #(nop) ADD file:386e8095830c34a79…   87.7MB    
<missing>      3 days ago      /bin/sh -c #(nop)  LABEL org.opencontainers.…   0B        
<missing>      3 days ago      /bin/sh -c #(nop)  ARG LAUNCHPAD_BUILD_ARCH     0B        
<missing>      3 days ago      /bin/sh -c #(nop)  ARG RELEASE                  0B        
```


### 3.4 Публікація в Docker Hub


## `docker push 14122005/ubuntu-lighttpd:1.0`

```
The push refers to repository [docker.io/14122005/ubuntu-lighttpd]
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
44136fa355b3: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
5effa35a78e4: Waiting
973cd1c1109b: Waiting
44136fa355b3: Pushed
1b28266b8aa6: Waiting
1b28266b8aa6: Waiting
5effa35a78e4: Pushed
1b28266b8aa6: Waiting
dcae43f677c9: Pushed
1b28266b8aa6: Pushed
973cd1c1109b: Pushed
1.0: digest: sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81 size: 855
```


## `docker stop andrii-web`

```
andrii-web
```


## `docker rm andrii-web`

```
andrii-web
```


## `docker rmi 14122005/ubuntu-lighttpd:1.0`

```
Untagged: 14122005/ubuntu-lighttpd:1.0
Deleted: sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81
```


## `docker pull 14122005/ubuntu-lighttpd:1.0`

```
1.0: Pulling from 14122005/ubuntu-lighttpd
1b28266b8aa6: Pulling fs layer
973cd1c1109b: Pulling fs layer
dcae43f677c9: Pulling fs layer
44136fa355b3: Already exists
1b28266b8aa6: Already exists
973cd1c1109b: Already exists
dcae43f677c9: Already exists
dcae43f677c9: Pull complete
1b28266b8aa6: Pull complete
5effa35a78e4: Download complete
Digest: sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81
Status: Downloaded newer image for 14122005/ubuntu-lighttpd:1.0
docker.io/14122005/ubuntu-lighttpd:1.0
```


### 3.5 Другий образ на основі власного


## `docker build -t 14122005/ubuntu-lighttpd:1.1 page/`

```
#0 building with "desktop-linux" instance using docker driver

#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 157B done
#1 DONE 0.1s

#2 [internal] load metadata for docker.io/14122005/ubuntu-lighttpd:1.0
#2 DONE 0.1s

#3 [internal] load .dockerignore
#3 transferring context: 2B done
#3 DONE 0.1s

#4 [1/2] FROM docker.io/14122005/ubuntu-lighttpd:1.0@sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81
#4 resolve docker.io/14122005/ubuntu-lighttpd:1.0@sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81 0.1s done
#4 DONE 0.2s

#5 [internal] load build context
#5 transferring context: 613B done
#5 DONE 0.2s

#6 [2/2] COPY index.html /var/www/html/index.html
#6 DONE 0.1s

#7 exporting to image
#7 exporting layers
#7 exporting layers 0.4s done
#7 exporting manifest sha256:630275acbc963f6afe27f9cb7506a2ea6eb78c45eada1cd941de6dc8393ac0cb 0.1s done
#7 exporting config sha256:aecfc31665b89faafd1a81d508e4163ba52743724b2c76e3e4afa61393691228 0.1s done
#7 exporting attestation manifest sha256:b767d301f790a815bf473c5de3fee1c9bde43bc0abc03280a9d1b49769ab4a05 0.1s done
#7 exporting manifest list sha256:e40e1952ca758fe1c806ceab53a8e1c6b5550e59955c8e5542d031c38eddab7a
#7 exporting manifest list sha256:e40e1952ca758fe1c806ceab53a8e1c6b5550e59955c8e5542d031c38eddab7a 0.1s done
#7 naming to docker.io/14122005/ubuntu-lighttpd:1.1 done
#7 unpacking to docker.io/14122005/ubuntu-lighttpd:1.1 0.0s done
#7 DONE 0.7s
```


## `docker run -d -p 8080:80 --name andrii-page 14122005/ubuntu-lighttpd:1.1`

```
1b8b8b7c4751b474bd850fec25848c720cd0e7ffe9b250d3249b94e6ed6b93d1
```


## `curl -i http://localhost:8080`

```
HTTP/1.1 200 OK
Content-Type: text/html
ETag: "3924922793"
Last-Modified: Thu, 17 Dec 2026 16:00:34 GMT
Content-Length: 574
Accept-Ranges: bytes
Date: Fri, 18 Dec 2026 20:18:00 GMT
Server: lighttpd/1.4.74

<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <title>Лабораторна робота 3 — образ 1.1</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 3rem; }
    h1 { color: #b45309; }
  </style>
</head>
<body>
  <h1>Системи віртуалізації та контейнеризації</h1>
  <p>Лабораторна робота 3. Образ 1.1 (на основі власного образу 1.0)</p>
  <p>Студент: Луценко Андрій</p>
  <p>Група: 6.F2.25-пі-с2</p>
</body>
</html>
```


## `docker images`

```
IMAGE                          ID             DISK USAGE   CONTENT SIZE   EXTRA
14122005/ubuntu-lighttpd:1.0   d639ac5e9135        120MB         30.3MB        
14122005/ubuntu-lighttpd:1.1   e40e1952ca75        120MB         30.3MB   U    
lab5-app:lab5-lutsenko         21bd97adb048        208MB         51.5MB        
mysql:8.4                      2eefa3710282        1.1GB          247MB        
postgres:17-alpine             84962f84a57f        439MB          121MB        
```


## `docker stop andrii-page`

```
andrii-page
```


## `docker rm andrii-page`

```
andrii-page
```


Образи 1.0 і 1.1 залишено локально для кроку ECR (3.6) і лабораторної 4.
