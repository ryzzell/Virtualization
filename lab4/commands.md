# Лабораторна 4 — журнал команд (варіант 3, префікс lab4-lutsenko, Docker Hub 14122005)

Команди виконано на хості Windows 11 (Docker Desktop). Нижче — реальний вивід.


### 3.1 Підготовка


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


### 3.2 Одна сторінка у двох вебсерверах (bind mount)


## `docker run -d --name "lab4-lutsenko-nginx" -p 8080:80 -v "$PWD/html:/usr/share/nginx/html:ro" nginx:1.28`

```
a606a68390b2746b9c25527c006ee3a99d66592bfb653df1e4d186cff398fd1c
Unable to find image 'nginx:1.28' locally
1.28: Pulling from library/nginx
6a7080264fc9: Pulling fs layer
400f8ac367e0: Pulling fs layer
f176d5d8a1c1: Pulling fs layer
63ef37274310: Pulling fs layer
4744f2344932: Pulling fs layer
39a24e95a1e9: Pulling fs layer
5435b2dcdf5c: Pulling fs layer
400f8ac367e0: Download complete
63ef37274310: Download complete
4744f2344932: Download complete
f176d5d8a1c1: Download complete
39a24e95a1e9: Download complete
58cb5962d863: Download complete
d245a399c084: Download complete
6a7080264fc9: Download complete
5435b2dcdf5c: Download complete
5435b2dcdf5c: Pull complete
63ef37274310: Pull complete
f176d5d8a1c1: Pull complete
6a7080264fc9: Pull complete
4744f2344932: Pull complete
39a24e95a1e9: Pull complete
400f8ac367e0: Pull complete
Digest: sha256:146adea4768b83c607d0bdfa4188464e3da6e0a3ad4475db1d1d8f64f27c29cc
Status: Downloaded newer image for nginx:1.28
```


## `docker run -d --name "lab4-lutsenko-apache" -p 8081:80 -v "$PWD/html:/usr/local/apache2/htdocs:ro" httpd:2.4-alpine`

```
6e1fa9d9a1130e8083356267fa4682b4fac2a86ec8c92c6c0c9d9a1425c7ae83
Unable to find image 'httpd:2.4-alpine' locally
2.4-alpine: Pulling from library/httpd
da0a1c98e295: Pulling fs layer
c16bfa66b48b: Pulling fs layer
289d28ecbccb: Pulling fs layer
54fd4f7d8081: Pulling fs layer
4f4fb700ef54: Pulling fs layer
977bd1625036: Pulling fs layer
6a2692df188f: Pulling fs layer
da0a1c98e295: Already exists
289d28ecbccb: Download complete
c16bfa66b48b: Download complete
4f4fb700ef54: Download complete
54fd4f7d8081: Download complete
289d28ecbccb: Pull complete
54fd4f7d8081: Pull complete
4f4fb700ef54: Pull complete
6a2692df188f: Download complete
977bd1625036: Download complete
280084cffc1f: Download complete
7a89c0e1342e: Download complete
977bd1625036: Pull complete
c16bfa66b48b: Pull complete
6a2692df188f: Pull complete
Digest: sha256:5f1037c652aeef1cba075073b478cccb3427c3926acf939f838f3eba33425b34
Status: Downloaded newer image for httpd:2.4-alpine
```


## `curl -fsS http://localhost:8080`

```
<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <title>Лабораторна робота 4</title>
</head>
<body>
  <h1>Системи віртуалізації та контейнеризації</h1>
  <p>Спеціальність: Інженерія програмного забезпечення, 2 курс</p>
  <p>Група: 6.F2.25-пі-с2</p>
  <p>Студент: Луценко Андрій</p>
</body>
</html>
```


## `curl -fsS http://localhost:8081`

```
<!DOCTYPE html>
<html lang="uk">
<head>
  <meta charset="UTF-8">
  <title>Лабораторна робота 4</title>
</head>
<body>
  <h1>Системи віртуалізації та контейнеризації</h1>
  <p>Спеціальність: Інженерія програмного забезпечення, 2 курс</p>
  <p>Група: 6.F2.25-пі-с2</p>
  <p>Студент: Луценко Андрій</p>
</body>
</html>
```


## `docker inspect lab4-lutsenko-nginx --format '{{json .Mounts}}'`

```
[{"Type":"bind","Source":"C:\\Users\\theel\\OneDrive\\Desktop\\Study\\ZNU\\Virtualization\\lab4\\lab4\\html","Destination":"/usr/share/nginx/html","Mode":"ro","RW":false,"Propagation":"rprivate"}]
```


## `docker inspect lab4-lutsenko-apache --format '{{json .Mounts}}'`

```
[{"Type":"bind","Source":"C:\\Users\\theel\\OneDrive\\Desktop\\Study\\ZNU\\Virtualization\\lab4\\lab4\\html","Destination":"/usr/local/apache2/htdocs","Mode":"ro","RW":false,"Propagation":"rprivate"}]
```


Повторне створення контейнерів із синтаксисом --mount


## `docker stop "lab4-lutsenko-nginx" "lab4-lutsenko-apache"`

```
lab4-lutsenko-nginx
lab4-lutsenko-apache
```


## `docker rm "lab4-lutsenko-nginx" "lab4-lutsenko-apache"`

```
lab4-lutsenko-nginx
lab4-lutsenko-apache
```


## `docker run -d --name "lab4-lutsenko-nginx" -p 8080:80 --mount "type=bind,src=$PWD/html,dst=/usr/share/nginx/html,readonly" nginx:1.28`

```
d2cad99bad7f06107aeb3e3e7ba2f4c50f32e69eb0b6f873ec9ceae45738ec39
```


## `docker run -d --name "lab4-lutsenko-apache" -p 8081:80 --mount "type=bind,src=$PWD/html,dst=/usr/local/apache2/htdocs,readonly" httpd:2.4-alpine`

```
a140346730b06fda79be9a0ec9663ac39cc8384f9e3ae4431d2af7cbc7d2fe1c
```


## `docker inspect lab4-lutsenko-nginx --format '{{json .Mounts}}'`

```
[{"Type":"bind","Source":"C:\\Users\\theel\\OneDrive\\Desktop\\Study\\ZNU\\Virtualization\\lab4\\lab4\\html","Destination":"/usr/share/nginx/html","Mode":"","RW":false,"Propagation":"rprivate"}]
```


## `docker inspect lab4-lutsenko-apache --format '{{json .Mounts}}'`

```
[{"Type":"bind","Source":"C:\\Users\\theel\\OneDrive\\Desktop\\Study\\ZNU\\Virtualization\\lab4\\lab4\\html","Destination":"/usr/local/apache2/htdocs","Mode":"","RW":false,"Propagation":"rprivate"}]
```


### 3.3 Дані MySQL та PostgreSQL в іменованих томах


## `docker volume create "lab4-lutsenko-mysql-data"`

```
lab4-lutsenko-mysql-data
```


## `docker volume create "lab4-lutsenko-postgres-data"`

```
lab4-lutsenko-postgres-data
```


## `docker run -d --name "lab4-lutsenko-mysql" --env-file mysql.env -v "lab4-lutsenko-mysql-data:/var/lib/mysql" mysql:8.4`

```
1f39318476d768eed528e39d0f3a64d26e461554df7dfaad7e5850eb9a600898
```


## `docker run -d --name "lab4-lutsenko-postgres" --env-file postgres.env -v "lab4-lutsenko-postgres-data:/var/lib/postgresql/data" postgres:17-alpine`

```
3be67a247ba6d6dbbb6e37dd3b6c5fa279ff4b0e1190e71edeedacfc3e6b9273
```


## `docker exec -i lab4-lutsenko-mysql mysql -uroot -p lab4   # SQL з stdin: CREATE TABLE / INSERT / SELECT (пароль із mysql.env)`

```
+----+-----------------------------+------------------+
| id | full_name                   | group_code       |
+----+-----------------------------+------------------+
|  1 | Луценко Андрій | 6.F2.25-пі-с2 |
+----+-----------------------------+------------------+
```


## `docker exec -i lab4-lutsenko-postgres psql -U postgres -d lab4   # SQL з stdin: CREATE TABLE / INSERT / SELECT`

```
CREATE TABLE
INSERT 0 1
 id |   full_name    |  group_code   
----+----------------+---------------
  1 | Луценко Андрій | 6.F2.25-пі-с2
(1 row)
```


## `docker inspect lab4-lutsenko-mysql lab4-lutsenko-postgres --format '{{.Name}} {{.Id}}'`

```
/lab4-lutsenko-mysql 1f39318476d768eed528e39d0f3a64d26e461554df7dfaad7e5850eb9a600898
/lab4-lutsenko-postgres 3be67a247ba6d6dbbb6e37dd3b6c5fa279ff4b0e1190e71edeedacfc3e6b9273
```


## `docker volume inspect lab4-lutsenko-mysql-data lab4-lutsenko-postgres-data`

```
[
    {
        "CreatedAt": "2026-12-18T20:20:48Z",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/lab4-lutsenko-mysql-data/_data",
        "Name": "lab4-lutsenko-mysql-data",
        "Options": null,
        "Scope": "local"
    },
    {
        "CreatedAt": "2026-12-18T20:20:48Z",
        "Driver": "local",
        "Labels": null,
        "Mountpoint": "/var/lib/docker/volumes/lab4-lutsenko-postgres-data/_data",
        "Name": "lab4-lutsenko-postgres-data",
        "Options": null,
        "Scope": "local"
    }
]
```


### 3.4 Заміна контейнерів без втрати записів


## `docker stop "lab4-lutsenko-mysql" "lab4-lutsenko-postgres"`

```
lab4-lutsenko-mysql
lab4-lutsenko-postgres
```


## `docker rm "lab4-lutsenko-mysql" "lab4-lutsenko-postgres"`

```
lab4-lutsenko-mysql
lab4-lutsenko-postgres
```


## `docker run -d --name "lab4-lutsenko-mysql" --env-file mysql.env --mount "type=volume,src=lab4-lutsenko-mysql-data,dst=/var/lib/mysql" mysql:8.4`

```
ce40b48c83d89d5ef17b0c166f3f2d308674891c4af31c26f9cd63e78cdfb59f
```


## `docker run -d --name "lab4-lutsenko-postgres" --env-file postgres.env --mount "type=volume,src=lab4-lutsenko-postgres-data,dst=/var/lib/postgresql/data" postgres:17-alpine`

```
116aa05257f2b3a172599ded7220f5078e81ddda5e20bdee634000c5b5c40980
```


## `SELECT * FROM student_record;  -- MySQL`

```
+----+-----------------------------+------------------+
| id | full_name                   | group_code       |
+----+-----------------------------+------------------+
|  1 | Луценко Андрій | 6.F2.25-пі-с2 |
+----+-----------------------------+------------------+
```


## `SELECT * FROM student_record;  -- PostgreSQL`

```
 id |   full_name    |  group_code   
----+----------------+---------------
  1 | Луценко Андрій | 6.F2.25-пі-с2
(1 row)
```


## `docker inspect lab4-lutsenko-mysql lab4-lutsenko-postgres --format '{{.Name}} {{.Id}}'`

```
/lab4-lutsenko-mysql ce40b48c83d89d5ef17b0c166f3f2d308674891c4af31c26f9cd63e78cdfb59f
/lab4-lutsenko-postgres 116aa05257f2b3a172599ded7220f5078e81ddda5e20bdee634000c5b5c40980
```


### 3.5 VOLUME у власному образі


## `docker build -f Dockerfile.volume -t "14122005/ubuntu-lighttpd:2.0" .`

```
#0 building with "desktop-linux" instance using docker driver

#1 [internal] load build definition from Dockerfile.volume
#1 transferring dockerfile: 148B done
#1 DONE 0.1s

#2 [internal] load metadata for docker.io/14122005/ubuntu-lighttpd:1.1
#2 DONE 0.1s

#3 [internal] load .dockerignore
#3 transferring context: 66B done
#3 DONE 0.1s

#4 [1/1] FROM docker.io/14122005/ubuntu-lighttpd:1.1@sha256:e40e1952ca758fe1c806ceab53a8e1c6b5550e59955c8e5542d031c38eddab7a
#4 resolve docker.io/14122005/ubuntu-lighttpd:1.1@sha256:e40e1952ca758fe1c806ceab53a8e1c6b5550e59955c8e5542d031c38eddab7a 0.0s done
#4 DONE 0.1s

#5 exporting to image
#5 exporting layers done
#5 exporting manifest sha256:4d88251357bdad70f4ddbe1aae7e49d3cf4b6fdab07c4a94f55c81e4ada3e442 0.0s done
#5 exporting config sha256:2aa24aa837278a623a93613a96387fba1a36d1fcccd1297211526794179302ac 0.0s done
#5 exporting attestation manifest sha256:5c56606f0677fd8b34251bf78c04cf5e8c97c5f1602498e35bf589d4cfdf7ebf 0.1s done
#5 exporting manifest list sha256:7c569271422438cdbaabe51e176468cc614b34a978a2dd02224af4dbe90c737a 0.0s done
#5 naming to docker.io/14122005/ubuntu-lighttpd:2.0
#5 naming to docker.io/14122005/ubuntu-lighttpd:2.0 done
#5 unpacking to docker.io/14122005/ubuntu-lighttpd:2.0 0.0s done
#5 DONE 0.2s
```


## `docker run -d --name "lab4-lutsenko-auto" -p 8082:80 "14122005/ubuntu-lighttpd:2.0"`

```
be4851a782ff922a6a97bfbdf78f5d5b259fc597e93806c8a35474a3df839187
```


## `docker inspect lab4-lutsenko-auto --format '{{json .Mounts}}'`

```
[{"Type":"volume","Name":"35ce60fe9784564e402533dba1109863d22d1844f40f0e415dd2d17b8aa98846","Source":"/var/lib/docker/volumes/35ce60fe9784564e402533dba1109863d22d1844f40f0e415dd2d17b8aa98846/_data","Destination":"/var/www/html","Driver":"local","Mode":"","RW":true,"Propagation":""}]
```


## `curl -fsS http://localhost:8082`

```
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


## `docker stop "lab4-lutsenko-auto"`

```
lab4-lutsenko-auto
```


## `docker rm -v "lab4-lutsenko-auto"`

```
lab4-lutsenko-auto
```


## `docker volume create "lab4-lutsenko-content"`

```
lab4-lutsenko-content
```


## `docker run -d --name "lab4-lutsenko-own" -p 8083:80 -v "lab4-lutsenko-content:/var/www/html" "14122005/ubuntu-lighttpd:2.0"`

```
5e7c32c26c5bf3c47b1ec6a9a3ff524964377a3eefff5537fc25109c61be70b0
```


## `docker inspect lab4-lutsenko-own --format '{{json .Mounts}}'`

```
[{"Type":"volume","Name":"lab4-lutsenko-content","Source":"/var/lib/docker/volumes/lab4-lutsenko-content/_data","Destination":"/var/www/html","Driver":"local","Mode":"z","RW":true,"Propagation":""}]
```


## `curl -fsS http://localhost:8083`

```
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


## `docker run -d --name "lab4-lutsenko-bind" -p 8082:80 -v "$PWD/html:/var/www/html" "14122005/ubuntu-lighttpd:2.0"`

```
ec4ea1d7c047a2461a0199044827e7dcc6520083cffe49a9a2fd698973e157f7
```


## `docker push "14122005/ubuntu-lighttpd:2.0"`

```
The push refers to repository [docker.io/14122005/ubuntu-lighttpd]
dcae43f677c9: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
dcae43f677c9: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
dcae43f677c9: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Waiting
dcae43f677c9: Layer already exists
44136fa355b3: Waiting
6396b77d7795: Waiting
973cd1c1109b: Layer already exists
c5ad802a0619: Waiting
1b28266b8aa6: Waiting
1b28266b8aa6: Waiting
44136fa355b3: Waiting
6396b77d7795: Waiting
c5ad802a0619: Waiting
c5ad802a0619: Waiting
1b28266b8aa6: Waiting
44136fa355b3: Already exists
6396b77d7795: Waiting
6396b77d7795: Waiting
c5ad802a0619: Waiting
1b28266b8aa6: Layer already exists
c5ad802a0619: Waiting
6396b77d7795: Pushed
c5ad802a0619: Pushed
2.0: digest: sha256:7c569271422438cdbaabe51e176468cc614b34a978a2dd02224af4dbe90c737a size: 856
```


## `docker pull "14122005/ubuntu-lighttpd:2.0"`

```
2.0: Pulling from 14122005/ubuntu-lighttpd
Digest: sha256:7c569271422438cdbaabe51e176468cc614b34a978a2dd02224af4dbe90c737a
Status: Image is up to date for 14122005/ubuntu-lighttpd:2.0
docker.io/14122005/ubuntu-lighttpd:2.0
```


### 3.6 Тимчасові файли tmpfs


## `docker run -d --name "lab4-lutsenko-memory" --tmpfs /scratch:size=16m python:3.12-slim sleep infinity`

```
80d7028d85cc46eaf93e79dd2b71b38e6bce35b0ddc35b68761e64b527784458
Unable to find image 'python:3.12-slim' locally
3.12-slim: Pulling from library/python
30cf67d7101c: Pulling fs layer
286d8c291daa: Pulling fs layer
e3e428093f5e: Pulling fs layer
40748add9f4f: Pulling fs layer
40748add9f4f: Already exists
286d8c291daa: Download complete
30cf67d7101c: Download complete
30cf67d7101c: Pull complete
21a336b2ac9e: Download complete
111e8faa2bc5: Download complete
e3e428093f5e: Download complete
e3e428093f5e: Pull complete
286d8c291daa: Pull complete
Digest: sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016
Status: Downloaded newer image for python:3.12-slim
```


## `docker exec lab4-lutsenko-memory sh -c 'echo temporary > /scratch/check.txt'`

```

```


## `docker exec lab4-lutsenko-memory cat /scratch/check.txt`

```
temporary
```


## `docker inspect lab4-lutsenko-memory --format '{{.Id}}'`

```
80d7028d85cc46eaf93e79dd2b71b38e6bce35b0ddc35b68761e64b527784458
```


## `docker stop lab4-lutsenko-memory`

```
lab4-lutsenko-memory
```


## `docker start lab4-lutsenko-memory`

```
lab4-lutsenko-memory
```


## `docker inspect lab4-lutsenko-memory --format '{{.Id}}'`

```
80d7028d85cc46eaf93e79dd2b71b38e6bce35b0ddc35b68761e64b527784458
```


## `docker exec lab4-lutsenko-memory sh -c 'test ! -e /scratch/check.txt && echo "file absent"'`

```
file absent
```


## `docker rm -f lab4-lutsenko-memory`

```
lab4-lutsenko-memory
```


## `docker rm -f lab4-lutsenko-memory`

```
lab4-lutsenko-memory
```


### 3.7 Резервна копія та відновлення


## `docker stop "lab4-lutsenko-own"`

```
lab4-lutsenko-own
```


## `mkdir -p backup`

```

```


## `docker run --rm --mount "type=volume,src=lab4-lutsenko-content,dst=/data,readonly" --mount "type=bind,src=$PWD/backup,dst=/backup" python:3.12-slim tar -C /data -cf /backup/html.tar .`

```

```


## `docker volume create "lab4-lutsenko-restored"`

```
lab4-lutsenko-restored
```


## `docker run --rm --mount "type=volume,src=lab4-lutsenko-restored,dst=/data" --mount "type=bind,src=$PWD/backup,dst=/backup,readonly" python:3.12-slim tar -C /data -xf /backup/html.tar`

```

```


## `docker run -d --name "lab4-lutsenko-restored-web" -p 8084:80 --mount "type=volume,src=lab4-lutsenko-restored,dst=/var/www/html" "14122005/ubuntu-lighttpd:2.0"`

```
88153e0fd606c303c979cf3fdd83a04b5e58f1cdf38b7042725e2c2f1019a871
```


## `curl -fsS http://localhost:8084`

```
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


### 3.8 Безпечне завершення


## `docker ps -a --filter "volume=lab4-lutsenko-content"`

```
CONTAINER ID   IMAGE                          COMMAND                  CREATED              STATUS                      PORTS     NAMES
5e7c32c26c5b   14122005/ubuntu-lighttpd:2.0   "lighttpd -D -f /etc…"   About a minute ago   Exited (0) 13 seconds ago             lab4-lutsenko-own
```


## `docker ps -a --filter "volume=lab4-lutsenko-restored"`

```
CONTAINER ID   IMAGE                          COMMAND                  CREATED          STATUS          PORTS                                     NAMES
88153e0fd606   14122005/ubuntu-lighttpd:2.0   "lighttpd -D -f /etc…"   12 seconds ago   Up 11 seconds   0.0.0.0:8084->80/tcp, [::]:8084->80/tcp   lab4-lutsenko-restored-web
```


## `docker ps -a --filter "name=lab4-lutsenko-"`

```
CONTAINER ID   IMAGE                          COMMAND                  CREATED              STATUS                      PORTS                                     NAMES
88153e0fd606   14122005/ubuntu-lighttpd:2.0   "lighttpd -D -f /etc…"   12 seconds ago       Up 11 seconds               0.0.0.0:8084->80/tcp, [::]:8084->80/tcp   lab4-lutsenko-restored-web
ec4ea1d7c047   14122005/ubuntu-lighttpd:2.0   "lighttpd -D -f /etc…"   About a minute ago   Up 59 seconds               0.0.0.0:8082->80/tcp, [::]:8082->80/tcp   lab4-lutsenko-bind
5e7c32c26c5b   14122005/ubuntu-lighttpd:2.0   "lighttpd -D -f /etc…"   About a minute ago   Exited (0) 13 seconds ago                                             lab4-lutsenko-own
116aa05257f2   postgres:17-alpine             "docker-entrypoint.s…"   About a minute ago   Up About a minute           5432/tcp                                  lab4-lutsenko-postgres
ce40b48c83d8   mysql:8.4                      "docker-entrypoint.s…"   About a minute ago   Up About a minute           3306/tcp, 33060/tcp                       lab4-lutsenko-mysql
a140346730b0   httpd:2.4-alpine               "httpd-foreground"       About a minute ago   Up About a minute           0.0.0.0:8081->80/tcp, [::]:8081->80/tcp   lab4-lutsenko-apache
d2cad99bad7f   nginx:1.28                     "/docker-entrypoint.…"   About a minute ago   Up About a minute           0.0.0.0:8080->80/tcp, [::]:8080->80/tcp   lab4-lutsenko-nginx
```


## `docker stop "lab4-lutsenko-nginx" "lab4-lutsenko-apache" "lab4-lutsenko-mysql" "lab4-lutsenko-postgres" "lab4-lutsenko-bind" "lab4-lutsenko-restored-web"`

```
lab4-lutsenko-nginx
lab4-lutsenko-apache
lab4-lutsenko-mysql
lab4-lutsenko-postgres
lab4-lutsenko-bind
lab4-lutsenko-restored-web
```


## `docker rm "lab4-lutsenko-nginx" "lab4-lutsenko-apache" "lab4-lutsenko-mysql" "lab4-lutsenko-postgres" "lab4-lutsenko-bind" "lab4-lutsenko-restored-web" "lab4-lutsenko-own"`

```
lab4-lutsenko-nginx
lab4-lutsenko-apache
lab4-lutsenko-mysql
lab4-lutsenko-postgres
lab4-lutsenko-bind
lab4-lutsenko-restored-web
lab4-lutsenko-own
```


## `docker volume rm "lab4-lutsenko-mysql-data" "lab4-lutsenko-postgres-data" "lab4-lutsenko-content" "lab4-lutsenko-restored"`

```
lab4-lutsenko-mysql-data
lab4-lutsenko-postgres-data
lab4-lutsenko-content
lab4-lutsenko-restored
```


## `docker ps -a`

```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```


## `docker volume ls`

```
DRIVER    VOLUME NAME
```
