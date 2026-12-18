# Лабораторна 6 — журнал команд (проєкт lab6, https://docker-compose.loc)

Команди виконано на хості Windows 11 (Docker Desktop). Нижче — реальний вивід.


### 3.1 Підготовка середовища


## `docker version`

```
Client: Docker Engine - Community
 Version:           29.10.2
 API version:       1.57
 Go version:        go1.27.5
 Git commit:        57d3ebd
 Built:             Thu Dec 10 20:28:42 2026
 OS/Arch:           windows/amd64
 Context:           desktop-linux

Server: Docker Desktop 4.103.0 (249122)
 Engine:
  Version:          29.10.2
  API version:      1.57 (minimum version 1.40)
  Go version:       go1.27.5
  Git commit:       d47b472
  Built:            Thu Dec 10 20:26:38 2026
  OS/Arch:          linux/amd64
  Experimental:     false
 containerd:
  Version:          v2.4.2
  GitCommit:        b7a25261e029d68978bbf290df0a62fc819b3c51
 runc:
  Version:          1.5.3
  GitCommit:        v1.5.3-0-g46365c62
 docker-init:
  Version:          0.19.0
  GitCommit:        de40ad0
```


## `docker compose version`

```
Docker Compose version v5.8.1
```


## `Get-NetTCPConnection -State Listen -LocalPort 80,443 -ErrorAction SilentlyContinue`

```

Ї®ав?ў 80/443 ­?ев® ­Ґ б«ге у
```


## `Select-String docker-compose.loc C:\Windows\System32\drivers\etc\hosts`

```
127.0.0.1 docker-compose.loc
```


Стартовий проєкт уже підготовлено в каталозі lab6 (клонування starter-репозиторію виконано раніше).


### 3.2 Підготовка застосунку


## `docker build -t lab6-python-check ./python_app`

```
#0 building with "desktop-linux" instance using docker driver

#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 367B done
#1 DONE 0.1s

#2 [internal] load metadata for docker.io/library/python:3.13-slim
#2 ...

#3 [auth] library/python:pull token for registry-1.docker.io
#3 DONE 0.0s

#2 [internal] load metadata for docker.io/library/python:3.13-slim
#2 DONE 1.1s

#4 [internal] load .dockerignore
#4 transferring context: 2B done
#4 DONE 0.1s

#5 [1/5] FROM docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
#5 resolve docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 0.1s done
#5 DONE 0.1s

#6 [internal] load build context
#6 transferring context: 883B done
#6 DONE 0.1s

#7 [2/5] WORKDIR /app
#7 CACHED

#8 [3/5] COPY requirements.txt .
#8 DONE 0.1s

#9 [4/5] RUN pip install --no-cache-dir -r requirements.txt
#9 2.298 Collecting Flask==3.1.3 (from -r requirements.txt (line 1))
#9 2.601   Downloading flask-3.1.3-py3-none-any.whl.metadata (3.2 kB)
#9 2.662 Collecting blinker>=1.9.0 (from Flask==3.1.3->-r requirements.txt (line 1))
#9 2.713   Downloading blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
#9 2.785 Collecting click>=8.1.3 (from Flask==3.1.3->-r requirements.txt (line 1))
#9 2.836   Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
#9 2.894 Collecting itsdangerous>=2.2.0 (from Flask==3.1.3->-r requirements.txt (line 1))
#9 2.946   Downloading itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
#9 3.011 Collecting jinja2>=3.1.2 (from Flask==3.1.3->-r requirements.txt (line 1))
#9 3.061   Downloading jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
#9 3.245 Collecting markupsafe>=2.1.1 (from Flask==3.1.3->-r requirements.txt (line 1))
#9 3.326   Downloading markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
#9 3.389 Collecting werkzeug>=3.1.0 (from Flask==3.1.3->-r requirements.txt (line 1))
#9 3.442   Downloading werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
#9 3.497 Downloading flask-3.1.3-py3-none-any.whl (103 kB)
#9 3.619 Downloading blinker-1.9.0-py3-none-any.whl (8.5 kB)
#9 3.670 Downloading click-8.5.1-py3-none-any.whl (126 kB)
#9 3.739 Downloading itsdangerous-2.2.0-py3-none-any.whl (16 kB)
#9 3.791 Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
#9 3.897 Downloading markupsafe-3.0.4-cp313-cp313-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
#9 3.950 Downloading werkzeug-3.1.9-py3-none-any.whl (228 kB)
#9 4.138 Installing collected packages: markupsafe, itsdangerous, click, blinker, werkzeug, jinja2, Flask
#9 4.560 
#9 4.561 Successfully installed Flask-3.1.3 blinker-1.9.0 click-8.5.1 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 werkzeug-3.1.9
#9 4.562 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
#9 4.563 
#9 4.563 [notice] A new release of pip is available: 26.2.2 -> 26.3.1
#9 4.563 [notice] To update, run: pip install --upgrade pip
#9 DONE 4.7s

#10 [5/5] COPY app.py .
#10 DONE 0.1s

#11 exporting to image
#11 exporting layers
#11 exporting layers 0.7s done
#11 exporting manifest sha256:40e0de8006ec0d34bc5104725bec642cd7fb7f1d49ad834300ee5ee845d9ae0a 0.0s done
#11 exporting config sha256:cdee2b31e287076a8d138edeca91c9a13fbfc93905745cd01b27d91f35d46d80 0.0s done
#11 exporting attestation manifest sha256:1e2f66832e34e897e49eb6f52f308f505bbb51a4a75a0478bb8bd2c8cfd5c156
#11 exporting attestation manifest sha256:1e2f66832e34e897e49eb6f52f308f505bbb51a4a75a0478bb8bd2c8cfd5c156 0.1s done
#11 exporting manifest list sha256:de27ff029ae55f1e0b55fce84f672b1d8ad5c17e1385478d40805af5f1b21b3c 0.0s done
#11 naming to docker.io/library/lab6-python-check:latest done
#11 unpacking to docker.io/library/lab6-python-check:latest
#11 unpacking to docker.io/library/lab6-python-check:latest 0.5s done
#11 DONE 1.5s
```


## `docker run -d --rm --name lab6-python-check -p 127.0.0.1:5050:5000 lab6-python-check`

```
284830b198622fffe01575dcd27ad80c954732767eb17b52b20f72533d8a247d
```


## `curl http://127.0.0.1:5050/articles`

```
[{"description":"This is a short description of the first article.","image":"https://picsum.photos/id/1/300/200","title":"First Article"},{"description":"This is a short description of the second article.","image":"https://picsum.photos/id/11/300/200","title":"Second Article"},{"description":"This is a short description of the third article.","image":"https://picsum.photos/id/20/300/200","title":"Third Article"}]
```


## `docker stop lab6-python-check`

```
lab6-python-check
```


## `docker image rm lab6-python-check`

```
Untagged: lab6-python-check:latest
Deleted: sha256:de27ff029ae55f1e0b55fce84f672b1d8ad5c17e1385478d40805af5f1b21b3c
```


### 3.3 Одноразові задачі та томи


## `docker compose config`

```
name: lab6
services:
  certboot:
    command:
      - $$CERT_GEN_COMMAND
    entrypoint:
      - /bin/sh
      - -c
    environment:
      CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj
        /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout
        /certs/server.key -out /certs/server.crt
    image: alpine/openssl:3.5.9
    networks:
      default: null
    volumes:
      - type: volume
        source: certs
        target: /certs
        volume: {}
  frontend-build:
    command:
      - npm
      - run
      - build:all
    environment:
      VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
      VITE_USERS_URL: https://docker-compose.loc/api/users
    image: node:24-alpine
    networks:
      default: null
    volumes:
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\frontend
        target: /app
        bind: {}
      - type: volume
        source: frontend-node-modules
        target: /app/node_modules
        volume: {}
      - type: volume
        source: frontend-dist
        target: /app/dist
        volume: {}
    working_dir: /app
  mysql:
    environment:
      MYSQL_DATABASE: mydb
      MYSQL_PASSWORD: ***
      MYSQL_ROOT_PASSWORD: ***
      MYSQL_USER: app
    image: mysql:8.4
    networks:
      back: null
    volumes:
      - type: volume
        source: db-data
        target: /var/lib/mysql
        volume: {}
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\php_app\init
        target: /docker-entrypoint-initdb.d
        read_only: true
        bind: {}
    healthcheck:
      test:
        - CMD-SHELL
        - mysqladmin ping -h 127.0.0.1 -u$$MYSQL_USER -p$$MYSQL_PASSWORD --silent
      timeout: 5s
      interval: 5s
      retries: 10
      start_period: 30s
  php-app:
    environment:
      DB_HOST: mysql
      DB_NAME: mydb
      DB_PASS: ***
      DB_USER: app
      WEB_DOCUMENT_ROOT: /app
    image: webdevops/php-apache:8.4
    networks:
      back: null
      front: null
    volumes:
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\php_app
        target: /app
        read_only: true
        bind: {}
    depends_on:
      mysql:
        condition: service_healthy
        required: true
  python-app:
    networks:
      front: null
    build:
      context: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\python_app
      dockerfile: Dockerfile
  web:
    configs:
      - source: nginx_conf
        target: /etc/nginx/conf.d/default.conf
    image: nginx:1.28-alpine
    networks:
      front: null
    volumes:
      - type: volume
        source: certs
        target: /etc/nginx/certs
        read_only: true
        volume: {}
      - type: volume
        source: frontend-dist
        target: /usr/share/nginx/html
        read_only: true
        volume: {}
    depends_on:
      certboot:
        condition: service_completed_successfully
        required: true
      frontend-build:
        condition: service_completed_successfully
        required: true
      php-app:
        condition: service_started
        required: true
      python-app:
        condition: service_started
        required: true
    ports:
      - mode: ingress
        target: 80
        published: "80"
        protocol: tcp
      - mode: ingress
        target: 443
        published: "443"
        protocol: tcp
networks:
  back:
    name: lab6_back
  default:
    name: lab6_default
  front:
    name: lab6_front
volumes:
  certs:
    name: lab6_certs
  db-data:
    name: lab6_db-data
  frontend-dist:
    name: lab6_frontend-dist
  frontend-node-modules:
    name: lab6_frontend-node-modules
configs:
  nginx_conf:
    name: lab6_nginx_conf
    file: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\nginx\nginx.conf
```


## `docker compose up certboot frontend-build`

```
Attaching to certboot-1, frontend-build-1

certboot-1 exited with code 0
frontend-build-1  | 
frontend-build-1  | > lab6-frontend@1.0.0 build:all
frontend-build-1  | > npm ci && npm run build
frontend-build-1  | 
frontend-build-1  | 
frontend-build-1  | added 35 packages, and audited 36 packages in 2s
frontend-build-1  | 
frontend-build-1  | 9 packages are looking for funding
frontend-build-1  |   run `npm fund` for details
frontend-build-1  | 
frontend-build-1  | found 0 vulnerabilities
frontend-build-1  | 
frontend-build-1  | > lab6-frontend@1.0.0 build
frontend-build-1  | > vite build
frontend-build-1  | 
frontend-build-1  | vite v8.3.8 building client environment for production...
frontend-build-1  | transforming...
frontend-build-1  | ✓ 13 modules transformed.
frontend-build-1  | rendering chunks...
frontend-build-1  | computing gzip size...
frontend-build-1  | dist/index.html                  0.53 kB │ gzip:  0.36 kB
frontend-build-1  | dist/assets/index-k4gRtzK-.css   0.03 kB │ gzip:  0.05 kB
frontend-build-1  | dist/assets/index-1mWL8QfX.js   65.96 kB │ gzip: 25.94 kB
frontend-build-1  | 
frontend-build-1  | ✓ built in 201ms

frontend-build-1 exited with code 0
 Image node:24-alpine Pulling 
 Image alpine/openssl:3.5.9 Pulling 
 255b05e30150 Pulling fs layer 0B
 881fc932939e Pulling fs layer 0B
 83945018ef1d Pulling fs layer 0B
 bb13f0333d2b Pulling fs layer 0B
 da0a1c98e295 Pulling fs layer 0B
 b2c0fd336fa5 Pulling fs layer 0B
 da0a1c98e295 Already exists 0B
 881fc932939e Downloading 2.097MB
 881fc932939e Downloading 2.097MB
 881fc932939e Download complete 0B
 881fc932939e Extracting 1B
 bb13f0333d2b Downloading 1.049MB
 881fc932939e Extracting 1B
 83945018ef1d Downloading 444B
 bb13f0333d2b Downloading 2.097MB
 255b05e30150 Downloading 1.049MB
 881fc932939e Pull complete 0B
 bb13f0333d2b Downloading 3.146MB
 83945018ef1d Download complete 0B
 255b05e30150 Downloading 1.049MB
 bb13f0333d2b Downloading 4.194MB
 255b05e30150 Download complete 0B
 255b05e30150 Extracting 1B
 bb13f0333d2b Downloading 6.291MB
 255b05e30150 Pull complete 0B
 Image alpine/openssl:3.5.9 Pulled 
 bb13f0333d2b Downloading 7.34MB
 bb13f0333d2b Downloading 8.389MB
 b2c0fd336fa5 Downloading 1.262MB
 bb13f0333d2b Downloading 10.49MB
 b2c0fd336fa5 Download complete 0B
 bb13f0333d2b Downloading 11.53MB
 bb13f0333d2b Downloading 12.58MB
 d9902ad27010 Download complete 0B
 bb13f0333d2b Downloading 13.63MB
 ca2f7377a0cf Download complete 0B
 bb13f0333d2b Downloading 14.68MB
 bb13f0333d2b Downloading 15.73MB
 bb13f0333d2b Downloading 17.83MB
 bb13f0333d2b Downloading 18.87MB
 bb13f0333d2b Downloading 19.92MB
 bb13f0333d2b Downloading 20.97MB
 bb13f0333d2b Downloading 22.02MB
 bb13f0333d2b Downloading 24.12MB
 bb13f0333d2b Downloading 25.17MB
 bb13f0333d2b Downloading 26.21MB
 bb13f0333d2b Downloading 27.26MB
 bb13f0333d2b Downloading 28.31MB
 bb13f0333d2b Downloading 30.41MB
 bb13f0333d2b Downloading 31.46MB
 bb13f0333d2b Downloading 32.51MB
 bb13f0333d2b Downloading 33.55MB
 bb13f0333d2b Downloading 34.6MB
 bb13f0333d2b Downloading 35.65MB
 bb13f0333d2b Downloading 37.75MB
 bb13f0333d2b Downloading 38.8MB
 bb13f0333d2b Downloading 39.85MB
 bb13f0333d2b Downloading 40.89MB
 bb13f0333d2b Downloading 41.94MB
 bb13f0333d2b Downloading 44.04MB
 bb13f0333d2b Downloading 45.09MB
 bb13f0333d2b Downloading 46.14MB
 bb13f0333d2b Downloading 47.19MB
 bb13f0333d2b Downloading 48.23MB
 bb13f0333d2b Downloading 49.28MB
 bb13f0333d2b Downloading 50.33MB
 bb13f0333d2b Downloading 51.38MB
 bb13f0333d2b Downloading 52.43MB
 bb13f0333d2b Downloading 54.53MB
 bb13f0333d2b Downloading 55.57MB
 bb13f0333d2b Downloading 56.62MB
 bb13f0333d2b Downloading 57.67MB
 bb13f0333d2b Download complete 0B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 1B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 2B
 bb13f0333d2b Extracting 3B
 bb13f0333d2b Extracting 3B
 b2c0fd336fa5 Pull complete 0B
 bb13f0333d2b Pull complete 0B
 83945018ef1d Pull complete 0B
 Image node:24-alpine Pulled 
 Volume lab6_frontend-node-modules Creating 
 Volume lab6_frontend-dist Creating 
 Volume lab6_certs Creating 
 Network lab6_default Creating 
 Volume lab6_frontend-node-modules Created 
 Volume lab6_frontend-dist Created 
 Volume lab6_certs Created 
 Network lab6_default Created 
 Container lab6-frontend-build-1 Creating 
 Container lab6-certboot-1 Creating 
 Container lab6-certboot-1 Created 
 Container lab6-frontend-build-1 Created 
 Container lab6-frontend-build-1 Starting 
 Container lab6-certboot-1 Starting 
 Container lab6-frontend-build-1 Started 
certboot-1  | ......+++++++++++++++++++++++++++++++++++++++*.....+..+...+......+++++++++++++++++++++++++++++++++++++++*...++++++
certboot-1  | ....+..+.........+.+++++++++++++++++++++++++++++++++++++++*...+.+.....+++++++++++++++++++++++++++++++++++++++*....+...+.....................+........+...++++++
 Container lab6-certboot-1 Started 
certboot-1  | -----
frontend-build-1  | npm notice
frontend-build-1  | npm notice New major version of npm available! 11.21.3 -> 12.2.3
frontend-build-1  | npm notice Changelog: https://github.com/npm/cli/releases/tag/v12.2.3
frontend-build-1  | npm notice To update run: npm install -g npm@12.2.3
frontend-build-1  | npm notice
```


## `docker compose ps --all`

```
NAME                    IMAGE                  COMMAND                  SERVICE          CREATED         STATUS                              PORTS
lab6-certboot-1         alpine/openssl:3.5.9   "/bin/sh -c $CERT_GE…"   certboot         5 seconds ago   Exited (0) 3 seconds ago            
lab6-frontend-build-1   node:24-alpine         "docker-entrypoint.s…"   frontend-build   5 seconds ago   Exited (0) Less than a second ago   
```


## `docker run --rm -v lab6_certs:/data alpine:3.22 ls -l /data`

```
total 8
-rw-r--r--    1 root     root          1180 Dec 18 20:33 server.crt
-rw-------    1 root     root          1704 Dec 18 20:33 server.key
Unable to find image 'alpine:3.22' locally
3.22: Pulling from library/alpine
710f3da1112f: Pulling fs layer
41efde5237a6: Download complete
f270d3a86df5: Download complete
710f3da1112f: Download complete
710f3da1112f: Pull complete
Digest: sha256:49340b346798875b5592e5d420241f2f9cfba5f47e62ebb1446a1b34734e898f
Status: Downloaded newer image for alpine:3.22
```


## `docker run --rm -v lab6_frontend-dist:/data alpine:3.22 ls -l /data`

```
total 16
drwxr-xr-x    2 root     root          4096 Dec 18 20:33 assets
-rwxrwxrwx    1 root     root          4286 Dec 18 20:33 favicon.ico
-rw-r--r--    1 root     root           533 Dec 18 20:33 index.html
```


### 3.4 API та база даних


## `docker compose config`

```
name: lab6
services:
  certboot:
    command:
      - $$CERT_GEN_COMMAND
    entrypoint:
      - /bin/sh
      - -c
    environment:
      CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj
        /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout
        /certs/server.key -out /certs/server.crt
    image: alpine/openssl:3.5.9
    networks:
      default: null
    volumes:
      - type: volume
        source: certs
        target: /certs
        volume: {}
  frontend-build:
    command:
      - npm
      - run
      - build:all
    environment:
      VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
      VITE_USERS_URL: https://docker-compose.loc/api/users
    image: node:24-alpine
    networks:
      default: null
    volumes:
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\frontend
        target: /app
        bind: {}
      - type: volume
        source: frontend-node-modules
        target: /app/node_modules
        volume: {}
      - type: volume
        source: frontend-dist
        target: /app/dist
        volume: {}
    working_dir: /app
  mysql:
    environment:
      MYSQL_DATABASE: mydb
      MYSQL_PASSWORD: ***
      MYSQL_ROOT_PASSWORD: ***
      MYSQL_USER: app
    image: mysql:8.4
    networks:
      back: null
    volumes:
      - type: volume
        source: db-data
        target: /var/lib/mysql
        volume: {}
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\php_app\init
        target: /docker-entrypoint-initdb.d
        read_only: true
        bind: {}
    healthcheck:
      test:
        - CMD-SHELL
        - mysqladmin ping -h 127.0.0.1 -u$$MYSQL_USER -p$$MYSQL_PASSWORD --silent
      timeout: 5s
      interval: 5s
      retries: 10
      start_period: 30s
  php-app:
    environment:
      DB_HOST: mysql
      DB_NAME: mydb
      DB_PASS: ***
      DB_USER: app
      WEB_DOCUMENT_ROOT: /app
    image: webdevops/php-apache:8.4
    networks:
      back: null
      front: null
    volumes:
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\php_app
        target: /app
        read_only: true
        bind: {}
    depends_on:
      mysql:
        condition: service_healthy
        required: true
  python-app:
    networks:
      front: null
    build:
      context: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\python_app
      dockerfile: Dockerfile
  web:
    configs:
      - source: nginx_conf
        target: /etc/nginx/conf.d/default.conf
    image: nginx:1.28-alpine
    networks:
      front: null
    volumes:
      - type: volume
        source: certs
        target: /etc/nginx/certs
        read_only: true
        volume: {}
      - type: volume
        source: frontend-dist
        target: /usr/share/nginx/html
        read_only: true
        volume: {}
    depends_on:
      certboot:
        condition: service_completed_successfully
        required: true
      frontend-build:
        condition: service_completed_successfully
        required: true
      php-app:
        condition: service_started
        required: true
      python-app:
        condition: service_started
        required: true
    ports:
      - mode: ingress
        target: 80
        published: "80"
        protocol: tcp
      - mode: ingress
        target: 443
        published: "443"
        protocol: tcp
networks:
  back:
    name: lab6_back
  default:
    name: lab6_default
  front:
    name: lab6_front
volumes:
  certs:
    name: lab6_certs
  db-data:
    name: lab6_db-data
  frontend-dist:
    name: lab6_frontend-dist
  frontend-node-modules:
    name: lab6_frontend-node-modules
configs:
  nginx_conf:
    name: lab6_nginx_conf
    file: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\nginx\nginx.conf
```


## `docker compose up -d --build python-app php-app mysql`

```
#1 [internal] load local bake definitions
#1 reading from stdin 637B 0.0s done
#1 DONE 0.0s

#2 [internal] load build definition from Dockerfile
#2 transferring dockerfile: 367B done
#2 DONE 0.0s

#3 [internal] load metadata for docker.io/library/python:3.13-slim
#3 DONE 0.5s

#4 [internal] load .dockerignore
#4 transferring context: 2B done
#4 DONE 0.0s

#5 [internal] load build context
#5 transferring context: 63B done
#5 DONE 0.0s

#6 [1/5] FROM docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
#6 resolve docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 0.1s done
#6 DONE 0.1s

#7 [2/5] WORKDIR /app
#7 CACHED

#8 [3/5] COPY requirements.txt .
#8 CACHED

#9 [4/5] RUN pip install --no-cache-dir -r requirements.txt
#9 CACHED

#10 [5/5] COPY app.py .
#10 CACHED

#11 exporting to image
#11 exporting layers
#11 exporting layers done
#11 exporting manifest sha256:7741cf3d8f642e1346ffe55c6f36cd5fa5e5ac70851fb2c3cc9d7a587022a22e 0.0s done
#11 exporting config sha256:cbc3cf5abdb154a68f2288dfaa3e8a841426b0c5a6c9301fda9628d2095b4167 0.0s done
#11 exporting attestation manifest sha256:e1618839e7de8317bd664f67dac8698b29ddd61f49e3893c5e683952d8e8d99d
#11 exporting attestation manifest sha256:e1618839e7de8317bd664f67dac8698b29ddd61f49e3893c5e683952d8e8d99d 0.0s done
#11 exporting manifest list sha256:941ba6a63e1aed68513d6dec02a8a498548b7ad8fdeed0f328e5f664fc8aa878 0.0s done
#11 naming to docker.io/library/lab6-python-app:latest done
#11 unpacking to docker.io/library/lab6-python-app:latest
#11 unpacking to docker.io/library/lab6-python-app:latest 0.6s done
#11 DONE 0.8s

#12 resolving provenance for metadata file
#12 DONE 0.0s
 Image webdevops/php-apache:8.4 Pulling 
 e32e8f996552 Pulling fs layer 0B
 86b29dd7f2a1 Pulling fs layer 0B
 dd291cfc5d57 Pulling fs layer 0B
 a256832b7c27 Pulling fs layer 0B
 559c779d6c26 Pulling fs layer 0B
 a8513693546d Pulling fs layer 0B
 f1a623aa0527 Pulling fs layer 0B
 7d1ce53020ee Pulling fs layer 0B
 086f088a1e36 Pulling fs layer 0B
 27e1f7250082 Pulling fs layer 0B
 4f4fb700ef54 Pulling fs layer 0B
 d19327af773d Pulling fs layer 0B
 2bc2a159013c Pulling fs layer 0B
 ee1b20daaee1 Pulling fs layer 0B
 d632b46e7f64 Pulling fs layer 0B
 18ac40d6563b Pulling fs layer 0B
 f61d5180e50f Pulling fs layer 0B
 f891069cf903 Pulling fs layer 0B
 941cb18ecbe3 Pulling fs layer 0B
 be2a4e3bbae4 Pulling fs layer 0B
 59a757929e86 Pulling fs layer 0B
 4f4fb700ef54 Already exists 0B
 7d1ce53020ee Downloading 249B
 7d1ce53020ee Downloading 249B
 7d1ce53020ee Download complete 0B
 dd291cfc5d57 Downloading 1.049MB
 dd291cfc5d57 Downloading 1.049MB
 559c779d6c26 Download complete 0B
 dd291cfc5d57 Download complete 0B
 2bc2a159013c Downloading 223B
 a8513693546d Downloading 1.049MB
 86b29dd7f2a1 Download complete 0B
 2bc2a159013c Download complete 0B
 a8513693546d Downloading 2.097MB
 a8513693546d Downloading 4.194MB
 a8513693546d Downloading 5.243MB
 d19327af773d Downloading 2.097MB
 e32e8f996552 Downloading 1.049MB
 a8513693546d Downloading 6.291MB
 d19327af773d Downloading 3.146MB
 e32e8f996552 Downloading 2.097MB
 a8513693546d Downloading 7.34MB
 a8513693546d Downloading 8.389MB
 d19327af773d Downloading 4.194MB
 e32e8f996552 Downloading 3.167MB
 a8513693546d Downloading 9.437MB
 d19327af773d Downloading 5.243MB
 e32e8f996552 Download complete 0B
 a8513693546d Downloading 10.49MB
 d19327af773d Downloading 7.34MB
 d19327af773d Downloading 8.389MB
 a8513693546d Downloading 11.53MB
 a8513693546d Downloading 12.58MB
 f1a623aa0527 Downloading 1.049MB
 d19327af773d Downloading 9.437MB
 a8513693546d Downloading 13.63MB
 f1a623aa0527 Downloading 2.097MB
 d19327af773d Downloading 10.49MB
 d19327af773d Downloading 11.53MB
 a8513693546d Downloading 14.68MB
 f1a623aa0527 Downloading 3.146MB
 d19327af773d Downloading 12.58MB
 a8513693546d Downloading 15.73MB
 f1a623aa0527 Downloading 4.194MB
 f1a623aa0527 Downloading 5.243MB
 d19327af773d Downloading 12.58MB
 a8513693546d Downloading 16.78MB
 f1a623aa0527 Downloading 5.243MB
 d19327af773d Downloading 13.63MB
 a8513693546d Downloading 16.78MB
 a8513693546d Downloading 17.83MB
 f1a623aa0527 Downloading 6.291MB
 d19327af773d Downloading 14.68MB
 f1a623aa0527 Downloading 7.34MB
 d19327af773d Downloading 16.78MB
 a8513693546d Downloading 18.87MB
 f1a623aa0527 Downloading 9.437MB
 d19327af773d Downloading 17.83MB
 a8513693546d Downloading 18.87MB
 a8513693546d Downloading 19.92MB
 f1a623aa0527 Downloading 10.49MB
 d19327af773d Downloading 17.83MB
 d19327af773d Downloading 18.87MB
 a8513693546d Downloading 19.92MB
 f1a623aa0527 Downloading 11.53MB
 d19327af773d Downloading 19.92MB
 a8513693546d Downloading 19.92MB
 f1a623aa0527 Downloading 12.58MB
 d19327af773d Downloading 19.92MB
 a8513693546d Downloading 20.97MB
 f1a623aa0527 Downloading 13.63MB
 a8513693546d Downloading 22.02MB
 f1a623aa0527 Downloading 14.68MB
 d19327af773d Downloading 20.97MB
 d19327af773d Downloading 22.02MB
 a8513693546d Downloading 22.02MB
 f1a623aa0527 Downloading 15.73MB
 a8513693546d Downloading 23.07MB
 f1a623aa0527 Downloading 16.78MB
 d19327af773d Downloading 23.07MB
 a8513693546d Downloading 23.07MB
 f1a623aa0527 Downloading 17.83MB
 d19327af773d Downloading 23.07MB
 a8513693546d Downloading 24.12MB
 f1a623aa0527 Downloading 18.87MB
 d19327af773d Downloading 24.12MB
 d19327af773d Downloading 25.17MB
 a8513693546d Downloading 24.12MB
 f1a623aa0527 Downloading 19.92MB
 f1a623aa0527 Downloading 20.97MB
 d19327af773d Downloading 25.17MB
 a8513693546d Downloading 24.12MB
 a8513693546d Downloading 25.17MB
 f1a623aa0527 Downloading 22.02MB
 d19327af773d Downloading 26.21MB
 f1a623aa0527 Downloading 23.07MB
 d19327af773d Downloading 27.26MB
 a8513693546d Downloading 26.21MB
 a8513693546d Downloading 26.21MB
 f1a623aa0527 Downloading 24.12MB
 d19327af773d Downloading 28.66MB
 d19327af773d Download complete 0B
 a8513693546d Downloading 27.26MB
 f1a623aa0527 Downloading 25.17MB
 f1a623aa0527 Downloading 26.21MB
 a8513693546d Downloading 28.31MB
 a8513693546d Downloading 28.31MB
 ee1b20daaee1 Downloading 1.049MB
 f1a623aa0527 Downloading 27.26MB
 a8513693546d Downloading 29.36MB
 ee1b20daaee1 Downloading 1.049MB
 f1a623aa0527 Downloading 27.26MB
 a8513693546d Downloading 30.41MB
 ee1b20daaee1 Downloading 2.097MB
 f1a623aa0527 Downloading 28.31MB
 a8513693546d Downloading 30.41MB
 ee1b20daaee1 Downloading 2.097MB
 f1a623aa0527 Downloading 29.36MB
 a8513693546d Downloading 31.46MB
 ee1b20daaee1 Downloading 3.146MB
 f1a623aa0527 Downloading 31.46MB
 a8513693546d Downloading 32.51MB
 ee1b20daaee1 Downloading 4.194MB
 f1a623aa0527 Downloading 32.51MB
 a8513693546d Downloading 32.51MB
 ee1b20daaee1 Downloading 4.194MB
 f1a623aa0527 Downloading 32.51MB
 a8513693546d Downloading 33.55MB
 ee1b20daaee1 Downloading 5.243MB
 f1a623aa0527 Downloading 33.55MB
 ee1b20daaee1 Downloading 6.291MB
 f1a623aa0527 Downloading 34.6MB
 a8513693546d Downloading 34.6MB
 a8513693546d Downloading 35.65MB
 ee1b20daaee1 Downloading 6.291MB
 f1a623aa0527 Downloading 35.65MB
 a8513693546d Downloading 35.65MB
 ee1b20daaee1 Downloading 7.34MB
 f1a623aa0527 Downloading 36.7MB
 a8513693546d Downloading 36.7MB
 ee1b20daaee1 Downloading 7.34MB
 f1a623aa0527 Downloading 36.7MB
 ee1b20daaee1 Downloading 8.389MB
 f1a623aa0527 Downloading 37.75MB
 a8513693546d Downloading 37.75MB
 a8513693546d Downloading 38.8MB
 ee1b20daaee1 Downloading 9.437MB
 f1a623aa0527 Downloading 38.8MB
 a8513693546d Downloading 38.8MB
 ee1b20daaee1 Downloading 9.437MB
 f1a623aa0527 Downloading 39.85MB
 a8513693546d Downloading 39.85MB
 ee1b20daaee1 Downloading 10.49MB
 f1a623aa0527 Downloading 39.85MB
 ee1b20daaee1 Downloading 10.49MB
 f1a623aa0527 Downloading 40.89MB
 a8513693546d Downloading 40.89MB
 a8513693546d Downloading 41.94MB
 ee1b20daaee1 Downloading 11.53MB
 f1a623aa0527 Downloading 41.94MB
 ee1b20daaee1 Downloading 12.58MB
 f1a623aa0527 Downloading 42.99MB
 a8513693546d Downloading 41.94MB
 a8513693546d Downloading 41.94MB
 ee1b20daaee1 Downloading 12.58MB
 f1a623aa0527 Downloading 42.99MB
 a8513693546d Downloading 41.94MB
 ee1b20daaee1 Downloading 13.63MB
 f1a623aa0527 Downloading 45.09MB
 ee1b20daaee1 Downloading 14.68MB
 f1a623aa0527 Downloading 45.09MB
 a8513693546d Downloading 44.04MB
 a8513693546d Downloading 45.09MB
 ee1b20daaee1 Downloading 15.73MB
 f1a623aa0527 Downloading 46.14MB
 a8513693546d Downloading 45.09MB
 ee1b20daaee1 Downloading 15.73MB
 f1a623aa0527 Downloading 46.14MB
 a8513693546d Downloading 46.14MB
 ee1b20daaee1 Downloading 16.78MB
 f1a623aa0527 Downloading 47.19MB
 a8513693546d Downloading 47.19MB
 ee1b20daaee1 Downloading 17.83MB
 f1a623aa0527 Downloading 48.23MB
 a8513693546d Downloading 47.19MB
 ee1b20daaee1 Downloading 18.87MB
 f1a623aa0527 Downloading 49.28MB
 a8513693546d Downloading 47.19MB
 ee1b20daaee1 Downloading 19.92MB
 f1a623aa0527 Downloading 50.33MB
 a8513693546d Downloading 47.19MB
 ee1b20daaee1 Downloading 19.92MB
 f1a623aa0527 Downloading 50.33MB
 a8513693546d Downloading 47.19MB
 ee1b20daaee1 Downloading 20.97MB
 f1a623aa0527 Downloading 51.38MB
 f1a623aa0527 Downloading 52.43MB
 a8513693546d Downloading 48.23MB
 ee1b20daaee1 Downloading 22.02MB
 a8513693546d Downloading 50.33MB
 ee1b20daaee1 Downloading 23.07MB
 f1a623aa0527 Downloading 53.48MB
 a8513693546d Downloading 50.33MB
 ee1b20daaee1 Downloading 24.12MB
 f1a623aa0527 Downloading 53.48MB
 a8513693546d Downloading 50.33MB
 ee1b20daaee1 Downloading 25.17MB
 f1a623aa0527 Downloading 54.53MB
 a8513693546d Downloading 52.43MB
 ee1b20daaee1 Downloading 26.21MB
 f1a623aa0527 Downloading 55.57MB
 ee1b20daaee1 Downloading 26.21MB
 f1a623aa0527 Downloading 56.62MB
 a8513693546d Downloading 52.43MB
 ee1b20daaee1 Downloading 27.26MB
 f1a623aa0527 Downloading 57.67MB
 a8513693546d Downloading 53.48MB
 a8513693546d Downloading 54.53MB
 ee1b20daaee1 Downloading 28.31MB
 f1a623aa0527 Downloading 58.72MB
 a8513693546d Downloading 54.53MB
 ee1b20daaee1 Download complete 0B
 f1a623aa0527 Downloading 58.72MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 55.57MB
 f1a623aa0527 Downloading 59.77MB
 086f088a1e36 Downloading 4.306kB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 56.62MB
 f1a623aa0527 Downloading 60.82MB
 086f088a1e36 Download complete 0B
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 57.67MB
 27e1f7250082 Download complete 0B
 f1a623aa0527 Downloading 61.87MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 58.72MB
 f1a623aa0527 Downloading 61.87MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 59.77MB
 f1a623aa0527 Downloading 62.91MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 60.82MB
 18ac40d6563b Downloading 1.049MB
 f1a623aa0527 Downloading 63.96MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 61.87MB
 18ac40d6563b Downloading 2.097MB
 f1a623aa0527 Downloading 65.01MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 63.96MB
 18ac40d6563b Downloading 2.097MB
 f1a623aa0527 Downloading 66.06MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 65.01MB
 18ac40d6563b Downloading 3.146MB
 f1a623aa0527 Downloading 66.06MB
 ee1b20daaee1 Extracting 1B
 a8513693546d Downloading 65.01MB
 18ac40d6563b Downloading 3.146MB
 f1a623aa0527 Downloading 67.11MB
 ee1b20daaee1 Extracting 1B
 f1a623aa0527 Downloading 67.11MB
 a8513693546d Downloading 66.06MB
 18ac40d6563b Downloading 4.194MB
 ee1b20daaee1 Extracting 2B
 a8513693546d Downloading 67.11MB
 18ac40d6563b Downloading 5.243MB
 f1a623aa0527 Downloading 68.16MB
 ee1b20daaee1 Extracting 2B
 f1a623aa0527 Downloading 69.21MB
 a8513693546d Downloading 68.16MB
 18ac40d6563b Downloading 6.291MB
 ee1b20daaee1 Extracting 2B
 a8513693546d Downloading 69.21MB
 18ac40d6563b Downloading 7.34MB
 f1a623aa0527 Downloading 70.25MB
 ee1b20daaee1 Extracting 2B
 a8513693546d Downloading 70.25MB
 18ac40d6563b Downloading 7.34MB
 f1a623aa0527 Downloading 70.25MB
 ee1b20daaee1 Extracting 2B
 a8513693546d Downloading 71.3MB
 18ac40d6563b Downloading 8.389MB
 f1a623aa0527 Downloading 71.3MB
 ee1b20daaee1 Extracting 2B
 f1a623aa0527 Downloading 71.3MB
 a8513693546d Downloading 72.35MB
 18ac40d6563b Downloading 9.437MB
 ee1b20daaee1 Extracting 2B
 a8513693546d Downloading 72.35MB
 18ac40d6563b Downloading 10.49MB
 f1a623aa0527 Downloading 72.35MB
 ee1b20daaee1 Pull complete 0B
 f1a623aa0527 Downloading 72.35MB
 a8513693546d Downloading 73.4MB
 18ac40d6563b Downloading 10.49MB
 a8513693546d Downloading 74.45MB
 18ac40d6563b Downloading 11.53MB
 f1a623aa0527 Downloading 73.4MB
 a8513693546d Downloading 75.5MB
 18ac40d6563b Downloading 12.58MB
 f1a623aa0527 Downloading 74.45MB
 a8513693546d Downloading 76.55MB
 18ac40d6563b Downloading 13.63MB
 f1a623aa0527 Downloading 74.45MB
 a8513693546d Downloading 77.59MB
 18ac40d6563b Download complete 0B
 f1a623aa0527 Downloading 75.5MB
 a8513693546d Downloading 78.64MB
 f1a623aa0527 Downloading 75.5MB
 941cb18ecbe3 Downloading 9.269kB
 a8513693546d Downloading 78.64MB
 f1a623aa0527 Downloading 76.55MB
 941cb18ecbe3 Download complete 0B
 f61d5180e50f Download complete 0B
 a8513693546d Downloading 79.69MB
 f1a623aa0527 Downloading 77.59MB
 f61d5180e50f Pull complete 0B
 f1a623aa0527 Downloading 77.59MB
 a8513693546d Downloading 80.74MB
 a8513693546d Downloading 81.79MB
 a256832b7c27 Download complete 0B
 f1a623aa0527 Downloading 78.64MB
 a8513693546d Downloading 82.84MB
 f1a623aa0527 Downloading 79.69MB
 be2a4e3bbae4 Download complete 0B
 a8513693546d Downloading 83.89MB
 f1a623aa0527 Downloading 79.69MB
 a8513693546d Downloading 84.93MB
 f1a623aa0527 Downloading 80.74MB
 a8513693546d Downloading 84.93MB
 f1a623aa0527 Downloading 80.74MB
 a8513693546d Downloading 85.98MB
 f1a623aa0527 Downloading 81.79MB
 f891069cf903 Downloading 1.049MB
 a8513693546d Downloading 87.03MB
 f1a623aa0527 Downloading 82.84MB
 f891069cf903 Downloading 1.049MB
 f891069cf903 Downloading 2.097MB
 a8513693546d Downloading 88.08MB
 f1a623aa0527 Downloading 83.89MB
 f1a623aa0527 Downloading 84.93MB
 f891069cf903 Downloading 3.146MB
 a8513693546d Download complete 0B
 f1a623aa0527 Downloading 85.98MB
 f891069cf903 Downloading 4.194MB
 f891069cf903 Downloading 4.194MB
 f1a623aa0527 Downloading 87.03MB
 f1a623aa0527 Downloading 88.08MB
 f891069cf903 Downloading 5.243MB
 59a757929e86 Downloading 1.049MB
 f891069cf903 Downloading 6.291MB
 59a757929e86 Downloading 2.097MB
 f1a623aa0527 Downloading 89.13MB
 f1a623aa0527 Downloading 90.18MB
 f891069cf903 Downloading 6.291MB
 59a757929e86 Downloading 3.146MB
 f891069cf903 Downloading 6.291MB
 59a757929e86 Downloading 3.146MB
 f1a623aa0527 Downloading 91.23MB
 f1a623aa0527 Downloading 92.27MB
 f891069cf903 Downloading 7.34MB
 59a757929e86 Downloading 3.146MB
 f1a623aa0527 Downloading 93.32MB
 f891069cf903 Downloading 8.389MB
 59a757929e86 Downloading 4.194MB
 f891069cf903 Downloading 8.389MB
 59a757929e86 Downloading 6.291MB
 f1a623aa0527 Downloading 94.37MB
 f1a623aa0527 Downloading 95.42MB
 f891069cf903 Downloading 9.437MB
 59a757929e86 Downloading 6.291MB
 f1a623aa0527 Downloading 96.47MB
 f891069cf903 Downloading 9.437MB
 59a757929e86 Downloading 7.34MB
 f891069cf903 Downloading 10.49MB
 59a757929e86 Downloading 8.389MB
 f1a623aa0527 Downloading 97.52MB
 f1a623aa0527 Downloading 98.57MB
 f891069cf903 Downloading 11.53MB
 59a757929e86 Downloading 8.389MB
 f891069cf903 Downloading 11.53MB
 59a757929e86 Downloading 9.437MB
 f1a623aa0527 Downloading 99.61MB
 f891069cf903 Downloading 11.53MB
 59a757929e86 Downloading 9.437MB
 f1a623aa0527 Downloading 99.61MB
 f1a623aa0527 Downloading 101.7MB
 f891069cf903 Downloading 11.53MB
 59a757929e86 Downloading 10.49MB
 59a757929e86 Downloading 11.53MB
 f1a623aa0527 Downloading 101.7MB
 f891069cf903 Downloading 11.53MB
 f1a623aa0527 Downloading 102.8MB
 f891069cf903 Downloading 12.58MB
 59a757929e86 Downloading 11.53MB
 f1a623aa0527 Downloading 103.8MB
 f891069cf903 Downloading 13.63MB
 59a757929e86 Downloading 12.58MB
 59a757929e86 Downloading 14.68MB
 f1a623aa0527 Downloading 104.9MB
 f891069cf903 Downloading 13.63MB
 f891069cf903 Downloading 14.68MB
 59a757929e86 Downloading 15.73MB
 f1a623aa0527 Downloading 105.9MB
 f891069cf903 Downloading 14.68MB
 59a757929e86 Downloading 16.78MB
 f1a623aa0527 Downloading 107MB
 f1a623aa0527 Downloading 108MB
 f891069cf903 Downloading 15.73MB
 59a757929e86 Downloading 17.83MB
 f1a623aa0527 Downloading 109.1MB
 f891069cf903 Downloading 15.73MB
 59a757929e86 Downloading 17.83MB
 f891069cf903 Downloading 16.78MB
 59a757929e86 Downloading 19.92MB
 f1a623aa0527 Downloading 110.1MB
 f891069cf903 Downloading 17.83MB
 59a757929e86 Downloading 20.97MB
 f1a623aa0527 Download complete 0B
 f1a623aa0527 Extracting 1B
 f891069cf903 Downloading 17.83MB
 59a757929e86 Downloading 22.02MB
 f1a623aa0527 Extracting 1B
 f891069cf903 Downloading 18.87MB
 59a757929e86 Downloading 24.12MB
 f1a623aa0527 Extracting 1B
 f891069cf903 Downloading 19.92MB
 59a757929e86 Downloading 24.12MB
 d632b46e7f64 Downloading 1.049MB
 f1a623aa0527 Extracting 1B
 f891069cf903 Downloading 19.92MB
 59a757929e86 Downloading 25.17MB
 d632b46e7f64 Downloading 2.097MB
 f1a623aa0527 Extracting 1B
 d632b46e7f64 Downloading 3.146MB
 f891069cf903 Downloading 19.92MB
 59a757929e86 Downloading 25.17MB
 f1a623aa0527 Extracting 1B
 d632b46e7f64 Downloading 3.146MB
 f891069cf903 Downloading 20.97MB
 59a757929e86 Downloading 26.21MB
 f1a623aa0527 Extracting 1B
 d632b46e7f64 Downloading 4.194MB
 f891069cf903 Downloading 22.02MB
 59a757929e86 Downloading 27.26MB
 f1a623aa0527 Extracting 1B
 f891069cf903 Downloading 23.07MB
 59a757929e86 Downloading 28.31MB
 d632b46e7f64 Downloading 5.243MB
 f1a623aa0527 Extracting 1B
 d632b46e7f64 Downloading 6.291MB
 f891069cf903 Downloading 23.07MB
 59a757929e86 Downloading 30.41MB
 f1a623aa0527 Extracting 1B
 d632b46e7f64 Downloading 7.34MB
 f891069cf903 Downloading 24.12MB
 59a757929e86 Downloading 30.41MB
 f1a623aa0527 Extracting 1B
 f891069cf903 Downloading 24.12MB
 59a757929e86 Downloading 31.46MB
 d632b46e7f64 Downloading 7.34MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 8.389MB
 f891069cf903 Downloading 25.17MB
 59a757929e86 Downloading 32.51MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 9.437MB
 f891069cf903 Downloading 25.17MB
 59a757929e86 Downloading 33.55MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 10.49MB
 f891069cf903 Downloading 26.21MB
 59a757929e86 Downloading 34.6MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 10.49MB
 f891069cf903 Downloading 27.26MB
 59a757929e86 Downloading 34.6MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 11.53MB
 f891069cf903 Downloading 27.26MB
 59a757929e86 Downloading 35.65MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 12.58MB
 f891069cf903 Downloading 28.31MB
 59a757929e86 Downloading 36.7MB
 f1a623aa0527 Extracting 2B
 f891069cf903 Downloading 28.31MB
 59a757929e86 Downloading 37.75MB
 d632b46e7f64 Downloading 13.63MB
 f1a623aa0527 Extracting 2B
 59a757929e86 Downloading 37.75MB
 d632b46e7f64 Downloading 14.68MB
 f891069cf903 Downloading 29.36MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 14.68MB
 f891069cf903 Download complete 0B
 59a757929e86 Downloading 38.8MB
 f1a623aa0527 Extracting 2B
 d632b46e7f64 Downloading 15.73MB
 59a757929e86 Downloading 39.85MB
 f1a623aa0527 Extracting 3B
 59a757929e86 Downloading 40.89MB
 d632b46e7f64 Downloading 16.78MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 17.83MB
 59a757929e86 Downloading 41.94MB
 f1a623aa0527 Extracting 3B
 59a757929e86 Downloading 42.99MB
 d632b46e7f64 Downloading 18.87MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 19.92MB
 59a757929e86 Downloading 44.04MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 20.97MB
 59a757929e86 Downloading 45.09MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 22.02MB
 59a757929e86 Downloading 46.14MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 23.07MB
 59a757929e86 Downloading 47.19MB
 f1a623aa0527 Extracting 3B
 59a757929e86 Downloading 49.28MB
 d632b46e7f64 Downloading 23.07MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 23.07MB
 59a757929e86 Downloading 50.33MB
 f1a623aa0527 Extracting 3B
 d632b46e7f64 Downloading 24.12MB
 59a757929e86 Downloading 51.38MB
 f1a623aa0527 Extracting 4B
 d632b46e7f64 Downloading 25.17MB
 59a757929e86 Downloading 52.43MB
 f1a623aa0527 Extracting 4B
 d632b46e7f64 Downloading 26.21MB
 59a757929e86 Downloading 53.48MB
 f1a623aa0527 Extracting 4B
 d632b46e7f64 Downloading 27.26MB
 59a757929e86 Downloading 55.57MB
 f1a623aa0527 Extracting 4B
 d632b46e7f64 Download complete 0B
 59a757929e86 Downloading 56.62MB
 f1a623aa0527 Extracting 4B
 59a757929e86 Downloading 57.67MB
 f1a623aa0527 Extracting 4B
 59a757929e86 Downloading 58.72MB
 f1a623aa0527 Extracting 4B
 59a757929e86 Downloading 60.82MB
 f1a623aa0527 Extracting 4B
 59a757929e86 Downloading 61.87MB
 f1a623aa0527 Extracting 4B
 59a757929e86 Downloading 62.91MB
 f1a623aa0527 Extracting 4B
 59a757929e86 Downloading 65.01MB
 f1a623aa0527 Extracting 5B
 59a757929e86 Downloading 66.06MB
 f1a623aa0527 Extracting 5B
 59a757929e86 Downloading 67.11MB
 f1a623aa0527 Extracting 5B
 59a757929e86 Downloading 69.21MB
 f1a623aa0527 Extracting 5B
 59a757929e86 Downloading 70.25MB
 2bc2a159013c Pull complete 0B
 f1a623aa0527 Pull complete 0B
 59a757929e86 Downloading 71.3MB
 18ac40d6563b Extracting 1B
 59a757929e86 Downloading 72.35MB
 27e1f7250082 Pull complete 0B
 18ac40d6563b Pull complete 0B
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 73.4MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 74.45MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 75.5MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 76.55MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 77.59MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 79.69MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 80.74MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 81.79MB
 f891069cf903 Extracting 1B
 59a757929e86 Downloading 82.84MB
 f891069cf903 Pull complete 0B
 59a757929e86 Downloading 83.89MB
 7d1ce53020ee Pull complete 0B
 be2a4e3bbae4 Pull complete 0B
 59a757929e86 Downloading 84.93MB
 4f4fb700ef54 Pull complete 0B
 559c779d6c26 Pull complete 0B
 59a757929e86 Downloading 85.98MB
 dd291cfc5d57 Extracting 1B
 86b29dd7f2a1 Pull complete 0B
 941cb18ecbe3 Pull complete 0B
 59a757929e86 Downloading 88.08MB
 dd291cfc5d57 Pull complete 0B
 a256832b7c27 Extracting 1B
 59a757929e86 Downloading 89.13MB
 a256832b7c27 Pull complete 0B
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 90.18MB
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 91.23MB
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 92.27MB
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 94.37MB
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 95.42MB
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 96.47MB
 d632b46e7f64 Extracting 1B
 59a757929e86 Downloading 97.52MB
 59a757929e86 Downloading 98.57MB
 d19327af773d Extracting 1B
 d632b46e7f64 Pull complete 0B
 59a757929e86 Downloading 99.61MB
 d19327af773d Extracting 1B
 59a757929e86 Downloading 100.7MB
 d19327af773d Extracting 1B
 59a757929e86 Downloading 102.8MB
 d19327af773d Extracting 1B
 59a757929e86 Downloading 103.4MB
 d19327af773d Extracting 1B
 59a757929e86 Download complete 0B
 d19327af773d Extracting 1B
 d19327af773d Extracting 1B
 d19327af773d Extracting 1B
 d19327af773d Extracting 1B
 d19327af773d Extracting 1B
 d19327af773d Extracting 1B
 d19327af773d Extracting 2B
 d19327af773d Extracting 2B
 d19327af773d Extracting 2B
 d19327af773d Extracting 2B
 d19327af773d Extracting 2B
 d19327af773d Extracting 2B
 d19327af773d Extracting 2B
 d19327af773d Pull complete 0B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 1B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 2B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 3B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 4B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 5B
 a8513693546d Extracting 6B
 a8513693546d Extracting 6B
 a8513693546d Pull complete 0B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 1B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 2B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 3B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 4B
 59a757929e86 Extracting 5B
 59a757929e86 Extracting 5B
 59a757929e86 Extracting 5B
 59a757929e86 Extracting 5B
 59a757929e86 Extracting 5B
 086f088a1e36 Extracting 1B
 59a757929e86 Pull complete 0B
 e32e8f996552 Extracting 1B
 086f088a1e36 Pull complete 0B
 e32e8f996552 Extracting 1B
 e32e8f996552 Extracting 1B
 e32e8f996552 Pull complete 0B
 Image webdevops/php-apache:8.4 Pulled 
 Image lab6-python-app Building 
 Image lab6-python-app Built 
 Volume lab6_db-data Creating 
 Network lab6_front Creating 
 Network lab6_back Creating 
 Volume lab6_db-data Created 
 Network lab6_front Created 
 Container lab6-python-app-1 Creating 
 Network lab6_back Created 
 Container lab6-mysql-1 Creating 
 Container lab6-python-app-1 Created 
 Container lab6-mysql-1 Created 
 Container lab6-php-app-1 Creating 
 Container lab6-php-app-1 Created 
 Container lab6-python-app-1 Starting 
 Container lab6-mysql-1 Starting 
 Container lab6-python-app-1 Started 
 Container lab6-mysql-1 Started 
 Container lab6-mysql-1 Waiting 
 Container lab6-mysql-1 Healthy 
 Container lab6-php-app-1 Starting 
 Container lab6-php-app-1 Started 
```


## `docker compose ps`

```
NAME                IMAGE                      COMMAND                  SERVICE      CREATED          STATUS                    PORTS
lab6-mysql-1        mysql:8.4                  "docker-entrypoint.s…"   mysql        19 seconds ago   Up 16 seconds (healthy)   3306/tcp, 33060/tcp
lab6-php-app-1      webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app      18 seconds ago   Up Less than a second     80/tcp, 443/tcp, 9000/tcp
lab6-python-app-1   lab6-python-app            "flask run --host 0.…"   python-app   19 seconds ago   Up 16 seconds             5000/tcp
```


## `docker compose logs mysql`

```
mysql-1  | 2026-12-18 20:34:19+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
mysql-1  | 2026-12-18 20:34:19+00:00 [Note] [Entrypoint]: Switching to dedicated user 'mysql'
mysql-1  | 2026-12-18 20:34:19+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
mysql-1  | 2026-12-18 20:34:20+00:00 [Note] [Entrypoint]: Initializing database files
mysql-1  | 2026-12-18T20:34:20.115561Z 0 [System] [MY-015017] [Server] MySQL Server Initialization - start.
mysql-1  | 2026-12-18T20:34:20.117031Z 0 [System] [MY-013169] [Server] /usr/sbin/mysqld (mysqld 8.4.13) initializing of server in progress as process 80
mysql-1  | 2026-12-18T20:34:20.117033Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
mysql-1  | 2026-12-18T20:34:20.128126Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
mysql-1  | 2026-12-18T20:34:20.762293Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
mysql-1  | 2026-12-18T20:34:23.111315Z 6 [Warning] [MY-010453] [Server] root@localhost is created with an empty password ! Please consider switching off the --initialize-insecure option.
mysql-1  | 2026-12-18T20:34:26.078054Z 0 [System] [MY-015018] [Server] MySQL Server Initialization - end.
mysql-1  | 2026-12-18 20:34:26+00:00 [Note] [Entrypoint]: Database files initialized
mysql-1  | 2026-12-18 20:34:26+00:00 [Note] [Entrypoint]: Starting temporary server
mysql-1  | 2026-12-18T20:34:26.153009Z 0 [System] [MY-015015] [Server] MySQL Server - start.
mysql-1  | 2026-12-18T20:34:26.464435Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 129
mysql-1  | 2026-12-18T20:34:26.464440Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
mysql-1  | 2026-12-18T20:34:26.490268Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
mysql-1  | 2026-12-18T20:34:27.113362Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
mysql-1  | 2026-12-18T20:34:27.608088Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
mysql-1  | 2026-12-18T20:34:27.608156Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
mysql-1  | 2026-12-18T20:34:27.615244Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
mysql-1  | 2026-12-18T20:34:27.632583Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Socket: /var/run/mysqld/mysqlx.sock
mysql-1  | 2026-12-18T20:34:27.632747Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 0  MySQL Community Server - GPL.
mysql-1  | 2026-12-18 20:34:27+00:00 [Note] [Entrypoint]: Temporary server started.
mysql-1  | '/var/lib/mysql/mysql.sock' -> '/var/run/mysqld/mysqld.sock'
mysql-1  | 2026-12-18 20:34:29+00:00 [Note] [Entrypoint]: Creating database mydb
mysql-1  | 2026-12-18 20:34:29+00:00 [Note] [Entrypoint]: Creating user app
mysql-1  | 2026-12-18 20:34:29+00:00 [Note] [Entrypoint]: Giving user app access to schema mydb
mysql-1  | 
mysql-1  | 2026-12-18 20:34:29+00:00 [Note] [Entrypoint]: /usr/local/bin/docker-entrypoint.sh: running /docker-entrypoint-initdb.d/db.sql
mysql-1  | 
mysql-1  | 
mysql-1  | 2026-12-18 20:34:29+00:00 [Note] [Entrypoint]: Stopping temporary server
mysql-1  | 2026-12-18T20:34:29.934796Z 14 [System] [MY-013172] [Server] Received SHUTDOWN from user root. Shutting down mysqld (Version: 8.4.13).
mysql-1  | 2026-12-18T20:34:30.888586Z 0 [System] [MY-010910] [Server] /usr/sbin/mysqld: Shutdown complete (mysqld 8.4.13)  MySQL Community Server - GPL.
mysql-1  | 2026-12-18T20:34:30.888630Z 0 [System] [MY-015016] [Server] MySQL Server - end.
mysql-1  | 2026-12-18 20:34:30+00:00 [Note] [Entrypoint]: Temporary server stopped
mysql-1  | 
mysql-1  | 2026-12-18 20:34:30+00:00 [Note] [Entrypoint]: MySQL init process done. Ready for start up.
mysql-1  | 
mysql-1  | 2026-12-18T20:34:30.954729Z 0 [System] [MY-015015] [Server] MySQL Server - start.
mysql-1  | 2026-12-18T20:34:31.230912Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 1
mysql-1  | 2026-12-18T20:34:31.230916Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
mysql-1  | 2026-12-18T20:34:31.241046Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
mysql-1  | 2026-12-18T20:34:31.782387Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
mysql-1  | 2026-12-18T20:34:32.159743Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
mysql-1  | 2026-12-18T20:34:32.159790Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
mysql-1  | 2026-12-18T20:34:32.165913Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
mysql-1  | 2026-12-18T20:34:32.194793Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Bind-address: '::' port: 33060, socket: /var/run/mysqld/mysqlx.sock
mysql-1  | 2026-12-18T20:34:32.194915Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 3306  MySQL Community Server - GPL.
```


### 3.5 Вебсервер і запуск проєкту


## `docker compose config`

```
name: lab6
services:
  certboot:
    command:
      - $$CERT_GEN_COMMAND
    entrypoint:
      - /bin/sh
      - -c
    environment:
      CERT_GEN_COMMAND: openssl req -x509 -nodes -newkey rsa:2048 -days 365 -subj
        /CN=docker-compose.loc -addext subjectAltName=DNS:docker-compose.loc -keyout
        /certs/server.key -out /certs/server.crt
    image: alpine/openssl:3.5.9
    networks:
      default: null
    volumes:
      - type: volume
        source: certs
        target: /certs
        volume: {}
  frontend-build:
    command:
      - npm
      - run
      - build:all
    environment:
      VITE_ARTICLES_URL: https://docker-compose.loc/api/articles
      VITE_USERS_URL: https://docker-compose.loc/api/users
    image: node:24-alpine
    networks:
      default: null
    volumes:
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\frontend
        target: /app
        bind: {}
      - type: volume
        source: frontend-node-modules
        target: /app/node_modules
        volume: {}
      - type: volume
        source: frontend-dist
        target: /app/dist
        volume: {}
    working_dir: /app
  mysql:
    environment:
      MYSQL_DATABASE: mydb
      MYSQL_PASSWORD: ***
      MYSQL_ROOT_PASSWORD: ***
      MYSQL_USER: app
    image: mysql:8.4
    networks:
      back: null
    volumes:
      - type: volume
        source: db-data
        target: /var/lib/mysql
        volume: {}
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\php_app\init
        target: /docker-entrypoint-initdb.d
        read_only: true
        bind: {}
    healthcheck:
      test:
        - CMD-SHELL
        - mysqladmin ping -h 127.0.0.1 -u$$MYSQL_USER -p$$MYSQL_PASSWORD --silent
      timeout: 5s
      interval: 5s
      retries: 10
      start_period: 30s
  php-app:
    environment:
      DB_HOST: mysql
      DB_NAME: mydb
      DB_PASS: ***
      DB_USER: app
      WEB_DOCUMENT_ROOT: /app
    image: webdevops/php-apache:8.4
    networks:
      back: null
      front: null
    volumes:
      - type: bind
        source: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\php_app
        target: /app
        read_only: true
        bind: {}
    depends_on:
      mysql:
        condition: service_healthy
        required: true
  python-app:
    networks:
      front: null
    build:
      context: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\python_app
      dockerfile: Dockerfile
  web:
    configs:
      - source: nginx_conf
        target: /etc/nginx/conf.d/default.conf
    image: nginx:1.28-alpine
    networks:
      front: null
    volumes:
      - type: volume
        source: certs
        target: /etc/nginx/certs
        read_only: true
        volume: {}
      - type: volume
        source: frontend-dist
        target: /usr/share/nginx/html
        read_only: true
        volume: {}
    depends_on:
      certboot:
        condition: service_completed_successfully
        required: true
      frontend-build:
        condition: service_completed_successfully
        required: true
      php-app:
        condition: service_started
        required: true
      python-app:
        condition: service_started
        required: true
    ports:
      - mode: ingress
        target: 80
        published: "80"
        protocol: tcp
      - mode: ingress
        target: 443
        published: "443"
        protocol: tcp
networks:
  back:
    name: lab6_back
  default:
    name: lab6_default
  front:
    name: lab6_front
volumes:
  certs:
    name: lab6_certs
  db-data:
    name: lab6_db-data
  frontend-dist:
    name: lab6_frontend-dist
  frontend-node-modules:
    name: lab6_frontend-node-modules
configs:
  nginx_conf:
    name: lab6_nginx_conf
    file: C:\Users\theel\OneDrive\Desktop\Study\ZNU\Virtualization\lab6\lab6\nginx\nginx.conf
```


## `docker compose down`

```
 Container lab6-php-app-1 Stopping 
 Container lab6-frontend-build-1 Stopping 
 Container lab6-python-app-1 Stopping 
 Container lab6-certboot-1 Stopping 
 Container lab6-frontend-build-1 Stopped 
 Container lab6-frontend-build-1 Removing 
 Container lab6-certboot-1 Stopped 
 Container lab6-certboot-1 Removing 
 Container lab6-frontend-build-1 Removed 
 Container lab6-certboot-1 Removed 
 Container lab6-python-app-1 Stopped 
 Container lab6-python-app-1 Removing 
 Container lab6-python-app-1 Removed 
 Container lab6-php-app-1 Stopped 
 Container lab6-php-app-1 Removing 
 Container lab6-php-app-1 Removed 
 Container lab6-mysql-1 Stopping 
 Container lab6-mysql-1 Stopped 
 Container lab6-mysql-1 Removing 
 Container lab6-mysql-1 Removed 
 Network lab6_default Removing 
 Network lab6_back Removing 
 Network lab6_front Removing 
 Network lab6_back Removed 
 Network lab6_default Removed 
 Network lab6_front Removed 
```


## `docker compose up -d --build`

```
#1 [internal] load local bake definitions
#1 reading from stdin 637B 0.0s done
#1 DONE 0.0s

#2 [internal] load build definition from Dockerfile
#2 transferring dockerfile: 367B done
#2 DONE 0.0s

#3 [internal] load metadata for docker.io/library/python:3.13-slim
#3 DONE 0.5s

#4 [internal] load .dockerignore
#4 transferring context: 2B done
#4 DONE 0.0s

#5 [internal] load build context
#5 transferring context: 63B done
#5 DONE 0.0s

#6 [1/5] FROM docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
#6 resolve docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 0.1s done
#6 DONE 0.1s

#7 [2/5] WORKDIR /app
#7 CACHED

#8 [3/5] COPY requirements.txt .
#8 CACHED

#9 [4/5] RUN pip install --no-cache-dir -r requirements.txt
#9 CACHED

#10 [5/5] COPY app.py .
#10 CACHED

#11 exporting to image
#11 exporting layers done
#11 exporting manifest sha256:7741cf3d8f642e1346ffe55c6f36cd5fa5e5ac70851fb2c3cc9d7a587022a22e done
#11 exporting config sha256:cbc3cf5abdb154a68f2288dfaa3e8a841426b0c5a6c9301fda9628d2095b4167 done
#11 exporting attestation manifest sha256:291834d10fec1e952f386dafb7fe8943f3dca236be9f511b9638619ddadfd0fa 0.0s done
#11 exporting manifest list sha256:570a512876cff1d416f6aea29ede8aa12d046923c0619d64fb4adb1789bb05f5 0.0s done
#11 naming to docker.io/library/lab6-python-app:latest
#11 naming to docker.io/library/lab6-python-app:latest done
#11 unpacking to docker.io/library/lab6-python-app:latest 0.0s done
#11 DONE 0.2s

#12 resolving provenance for metadata file
#12 DONE 0.0s
 Image nginx:1.28-alpine Pulling 
 0151c82f84a9 Pulling fs layer 0B
 d631a49fb4f7 Pulling fs layer 0B
 1d9cbdb003be Pulling fs layer 0B
 589002ba0eae Pulling fs layer 0B
 44fa0a5a779f Pulling fs layer 0B
 8f7c784e2471 Pulling fs layer 0B
 e914c6e98e37 Pulling fs layer 0B
 98104829f3fe Pulling fs layer 0B
 1d9cbdb003be Downloading 1.049MB
 1d9cbdb003be Download complete 0B
 d631a49fb4f7 Download complete 0B
 8f7c784e2471 Download complete 0B
 98104829f3fe Download complete 0B
 589002ba0eae Downloading 1.049MB
 589002ba0eae Downloading 2.097MB
 e914c6e98e37 Download complete 0B
 44fa0a5a779f Download complete 0B
 589002ba0eae Download complete 0B
 589002ba0eae Extracting 1B
 589002ba0eae Extracting 1B
 589002ba0eae Extracting 1B
 0151c82f84a9 Downloading 1.049MB
 1d9cbdb003be Extracting 1B
 589002ba0eae Pull complete 0B
 0151c82f84a9 Downloading 2.097MB
 f2baa5b25d86 Download complete 0B
 1d9cbdb003be Extracting 1B
 0151c82f84a9 Downloading 3.146MB
 1d9cbdb003be Pull complete 0B
 0151c82f84a9 Downloading 5.243MB
 8654f8d1249e Downloading 885.9kB
 d631a49fb4f7 Pull complete 0B
 e914c6e98e37 Pull complete 0B
 8654f8d1249e Download complete 0B
 0151c82f84a9 Downloading 6.291MB
 8f7c784e2471 Pull complete 0B
 98104829f3fe Extracting 1B
 44fa0a5a779f Pull complete 0B
 0151c82f84a9 Downloading 7.34MB
 98104829f3fe Pull complete 0B
 0151c82f84a9 Downloading 8.389MB
 0151c82f84a9 Downloading 10.49MB
 0151c82f84a9 Downloading 11.53MB
 0151c82f84a9 Downloading 13.63MB
 0151c82f84a9 Downloading 14.68MB
 0151c82f84a9 Downloading 15.73MB
 0151c82f84a9 Downloading 17.83MB
 0151c82f84a9 Downloading 18.87MB
 0151c82f84a9 Downloading 18.87MB
 0151c82f84a9 Download complete 0B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Extracting 1B
 0151c82f84a9 Pull complete 0B
 Image nginx:1.28-alpine Pulled 
 Image lab6-python-app Building 
 Image lab6-python-app Built 
 Network lab6_back Creating 
 Network lab6_default Creating 
 Network lab6_front Creating 
 Network lab6_default Created 
 Container lab6-certboot-1 Creating 
 Container lab6-frontend-build-1 Creating 
 Network lab6_back Created 
 Container lab6-mysql-1 Creating 
 Network lab6_front Created 
 Container lab6-python-app-1 Creating 
 Container lab6-frontend-build-1 Created 
 Container lab6-certboot-1 Created 
 Container lab6-mysql-1 Created 
 Container lab6-php-app-1 Creating 
 Container lab6-python-app-1 Created 
 Container lab6-php-app-1 Created 
 Container lab6-web-1 Creating 
 Container lab6-web-1 Created 
 Container lab6-certboot-1 Starting 
 Container lab6-frontend-build-1 Starting 
 Container lab6-mysql-1 Starting 
 Container lab6-python-app-1 Starting 
 Container lab6-certboot-1 Started 
 Container lab6-certboot-1 Waiting 
 Container lab6-frontend-build-1 Started 
 Container lab6-frontend-build-1 Waiting 
 Container lab6-certboot-1 Exited 
 Container lab6-mysql-1 Started 
 Container lab6-mysql-1 Waiting 
 Container lab6-python-app-1 Started 
 Container lab6-frontend-build-1 Exited 
 Container lab6-mysql-1 Healthy 
 Container lab6-php-app-1 Starting 
 Container lab6-php-app-1 Started 
 Container lab6-web-1 Starting 
 Container lab6-web-1 Started 
```


## `docker compose ps --all`

```
NAME                    IMAGE                      COMMAND                  SERVICE          CREATED          STATUS                      PORTS
lab6-certboot-1         alpine/openssl:3.5.9       "/bin/sh -c $CERT_GE…"   certboot         11 seconds ago   Exited (0) 10 seconds ago   
lab6-frontend-build-1   node:24-alpine             "docker-entrypoint.s…"   frontend-build   11 seconds ago   Exited (0) 5 seconds ago    
lab6-mysql-1            mysql:8.4                  "docker-entrypoint.s…"   mysql            11 seconds ago   Up 9 seconds (healthy)      3306/tcp, 33060/tcp
lab6-php-app-1          webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app          11 seconds ago   Up 3 seconds                80/tcp, 443/tcp, 9000/tcp
lab6-python-app-1       lab6-python-app            "flask run --host 0.…"   python-app       11 seconds ago   Up 9 seconds                5000/tcp
lab6-web-1              nginx:1.28-alpine          "/docker-entrypoint.…"   web              11 seconds ago   Up 3 seconds                0.0.0.0:80->80/tcp, [::]:80->80/tcp, 0.0.0.0:443->443/tcp, [::]:443->443/tcp
```


### 3.6 Перевірка застосунку


## `curl -k https://docker-compose.loc/api/articles`

```
[{"description":"This is a short description of the first article.","image":"https://picsum.photos/id/1/300/200","title":"First Article"},{"description":"This is a short description of the second article.","image":"https://picsum.photos/id/11/300/200","title":"Second Article"},{"description":"This is a short description of the third article.","image":"https://picsum.photos/id/20/300/200","title":"Third Article"}]
```


## `curl -k https://docker-compose.loc/api/users`

```
[{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"5","username":"lutsenko","email":"lutsenko@example.com","image":"https:\/\/picsum.photos\/id\/237\/300\/300"}]
```


## `curl -I http://docker-compose.loc`

```
HTTP/1.1 301 Moved Permanently
Server: nginx/1.28.3
Date: Fri, 18 Dec 2026 20:35:10 GMT
Content-Type: text/html
Content-Length: 169
Connection: keep-alive
Location: https://docker-compose.loc/
```


### 3.7 Розділення мереж


## `docker compose exec web getent hosts mysql; echo $?`

```

```


## `docker compose exec php-app getent hosts mysql`

```
172.19.0.2      mysql
```


## `docker compose ps`

```
NAME                IMAGE                      COMMAND                  SERVICE      CREATED          STATUS                    PORTS
lab6-mysql-1        mysql:8.4                  "docker-entrypoint.s…"   mysql        39 seconds ago   Up 37 seconds (healthy)   3306/tcp, 33060/tcp
lab6-php-app-1      webdevops/php-apache:8.4   "/entrypoint supervi…"   php-app      39 seconds ago   Up 31 seconds             80/tcp, 443/tcp, 9000/tcp
lab6-python-app-1   lab6-python-app            "flask run --host 0.…"   python-app   39 seconds ago   Up 37 seconds             5000/tcp
lab6-web-1          nginx:1.28-alpine          "/docker-entrypoint.…"   web          39 seconds ago   Up 31 seconds             0.0.0.0:80->80/tcp, [::]:80->80/tcp, 0.0.0.0:443->443/tcp, [::]:443->443/tcp
```


### 3.8 Збереження даних


## `docker compose exec mysql mysql -u app -p mydb  # INSERT через stdin (пароль із .env)`

```
username	email
johndoe	johndoe@example.com
janedoe	janedoe@example.com
bobsmith	bobsmith@example.com
alicesmith	alicesmith@example.com
lutsenko	lutsenko@example.com
lab6-test	test@example.com
```


## `docker compose down`

```
 Container lab6-web-1 Stopping 
 Container lab6-web-1 Stopped 
 Container lab6-web-1 Removing 
 Container lab6-web-1 Removed 
 Container lab6-certboot-1 Stopping 
 Container lab6-php-app-1 Stopping 
 Container lab6-frontend-build-1 Stopping 
 Container lab6-python-app-1 Stopping 
 Container lab6-frontend-build-1 Stopped 
 Container lab6-frontend-build-1 Removing 
 Container lab6-certboot-1 Stopped 
 Container lab6-certboot-1 Removing 
 Container lab6-frontend-build-1 Removed 
 Container lab6-certboot-1 Removed 
 Container lab6-python-app-1 Stopped 
 Container lab6-python-app-1 Removing 
 Container lab6-python-app-1 Removed 
 Container lab6-php-app-1 Stopped 
 Container lab6-php-app-1 Removing 
 Container lab6-php-app-1 Removed 
 Container lab6-mysql-1 Stopping 
 Container lab6-mysql-1 Stopped 
 Container lab6-mysql-1 Removing 
 Container lab6-mysql-1 Removed 
 Network lab6_back Removing 
 Network lab6_front Removing 
 Network lab6_default Removing 
 Network lab6_default Removed 
 Network lab6_front Removed 
 Network lab6_back Removed 
```


## `docker compose up -d --wait`

```
 Network lab6_default Creating 
 Network lab6_back Creating 
 Network lab6_front Creating 
 Network lab6_default Created 
 Container lab6-certboot-1 Creating 
 Container lab6-frontend-build-1 Creating 
 Network lab6_back Created 
 Container lab6-mysql-1 Creating 
 Network lab6_front Created 
 Container lab6-python-app-1 Creating 
 Container lab6-certboot-1 Created 
 Container lab6-frontend-build-1 Created 
 Container lab6-mysql-1 Created 
 Container lab6-php-app-1 Creating 
 Container lab6-python-app-1 Created 
 Container lab6-php-app-1 Created 
 Container lab6-web-1 Creating 
 Container lab6-web-1 Created 
 Container lab6-frontend-build-1 Starting 
 Container lab6-mysql-1 Starting 
 Container lab6-certboot-1 Starting 
 Container lab6-python-app-1 Starting 
 Container lab6-frontend-build-1 Started 
 Container lab6-frontend-build-1 Waiting 
 Container lab6-mysql-1 Started 
 Container lab6-mysql-1 Waiting 
 Container lab6-certboot-1 Started 
 Container lab6-certboot-1 Waiting 
 Container lab6-python-app-1 Started 
 Container lab6-certboot-1 Exited 
 Container lab6-frontend-build-1 Exited 
 Container lab6-mysql-1 Healthy 
 Container lab6-php-app-1 Starting 
 Container lab6-php-app-1 Started 
 Container lab6-web-1 Starting 
 Container lab6-web-1 Started 
 Container lab6-mysql-1 Waiting 
 Container lab6-certboot-1 Waiting 
 Container lab6-frontend-build-1 Waiting 
 Container lab6-web-1 Waiting 
 Container lab6-python-app-1 Waiting 
 Container lab6-php-app-1 Waiting 
 Container lab6-frontend-build-1 Exited 
 Container lab6-certboot-1 Exited 
 Container lab6-web-1 Healthy 
 Container lab6-mysql-1 Healthy 
 Container lab6-php-app-1 Healthy 
 Container lab6-python-app-1 Healthy 
```


## `curl -k https://docker-compose.loc/api/users`

```
[{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"5","username":"lutsenko","email":"lutsenko@example.com","image":"https:\/\/picsum.photos\/id\/237\/300\/300"},{"id":"6","username":"lab6-test","email":"test@example.com","image":null}]
```


## `docker compose down --volumes`

```
 Container lab6-web-1 Stopping 
 Container lab6-web-1 Stopped 
 Container lab6-web-1 Removing 
 Container lab6-web-1 Removed 
 Container lab6-php-app-1 Stopping 
 Container lab6-certboot-1 Stopping 
 Container lab6-python-app-1 Stopping 
 Container lab6-frontend-build-1 Stopping 
 Container lab6-certboot-1 Stopped 
 Container lab6-certboot-1 Removing 
 Container lab6-frontend-build-1 Stopped 
 Container lab6-frontend-build-1 Removing 
 Container lab6-certboot-1 Removed 
 Container lab6-frontend-build-1 Removed 
 Container lab6-python-app-1 Stopped 
 Container lab6-python-app-1 Removing 
 Container lab6-python-app-1 Removed 
 Container lab6-php-app-1 Stopped 
 Container lab6-php-app-1 Removing 
 Container lab6-php-app-1 Removed 
 Container lab6-mysql-1 Stopping 
 Container lab6-mysql-1 Stopped 
 Container lab6-mysql-1 Removing 
 Container lab6-mysql-1 Removed 
 Network lab6_back Removing 
 Network lab6_front Removing 
 Volume lab6_frontend-dist Removing 
 Volume lab6_certs Removing 
 Network lab6_default Removing 
 Volume lab6_frontend-node-modules Removing 
 Volume lab6_frontend-dist Removed 
 Volume lab6_db-data Removing 
 Volume lab6_certs Removed 
 Volume lab6_frontend-node-modules Removed 
 Volume lab6_db-data Removed 
 Network lab6_front Removed 
 Network lab6_default Removed 
 Network lab6_back Removed 
```


## `docker compose up -d --wait`

```
 Network lab6_front Creating 
 Volume lab6_db-data Creating 
 Volume lab6_certs Creating 
 Volume lab6_frontend-dist Creating 
 Volume lab6_frontend-node-modules Creating 
 Network lab6_default Creating 
 Network lab6_back Creating 
 Volume lab6_db-data Created 
 Volume lab6_frontend-dist Created 
 Volume lab6_certs Created 
 Volume lab6_frontend-node-modules Created 
 Network lab6_front Created 
 Container lab6-python-app-1 Creating 
 Network lab6_default Created 
 Container lab6-frontend-build-1 Creating 
 Container lab6-certboot-1 Creating 
 Network lab6_back Created 
 Container lab6-mysql-1 Creating 
 Container lab6-python-app-1 Created 
 Container lab6-certboot-1 Created 
 Container lab6-frontend-build-1 Created 
 Container lab6-mysql-1 Created 
 Container lab6-php-app-1 Creating 
 Container lab6-php-app-1 Created 
 Container lab6-web-1 Creating 
 Container lab6-web-1 Created 
 Container lab6-certboot-1 Starting 
 Container lab6-frontend-build-1 Starting 
 Container lab6-mysql-1 Starting 
 Container lab6-python-app-1 Starting 
 Container lab6-certboot-1 Started 
 Container lab6-certboot-1 Waiting 
 Container lab6-frontend-build-1 Started 
 Container lab6-frontend-build-1 Waiting 
 Container lab6-certboot-1 Exited 
 Container lab6-mysql-1 Started 
 Container lab6-mysql-1 Waiting 
 Container lab6-python-app-1 Started 
 Container lab6-frontend-build-1 Exited 
 Container lab6-mysql-1 Healthy 
 Container lab6-php-app-1 Starting 
 Container lab6-php-app-1 Started 
 Container lab6-web-1 Starting 
 Container lab6-web-1 Started 
 Container lab6-certboot-1 Waiting 
 Container lab6-frontend-build-1 Waiting 
 Container lab6-web-1 Waiting 
 Container lab6-python-app-1 Waiting 
 Container lab6-php-app-1 Waiting 
 Container lab6-mysql-1 Waiting 
 Container lab6-frontend-build-1 Exited 
 Container lab6-certboot-1 Exited 
 Container lab6-python-app-1 Healthy 
 Container lab6-mysql-1 Healthy 
 Container lab6-web-1 Healthy 
 Container lab6-php-app-1 Healthy 
```


## `curl -k https://docker-compose.loc/api/users`

```
[{"id":"1","username":"johndoe","email":"johndoe@example.com","image":"https:\/\/picsum.photos\/id\/64\/300\/300"},{"id":"2","username":"janedoe","email":"janedoe@example.com","image":"https:\/\/picsum.photos\/id\/65\/300\/300"},{"id":"3","username":"bobsmith","email":"bobsmith@example.com","image":"https:\/\/picsum.photos\/id\/342\/300\/300"},{"id":"4","username":"alicesmith","email":"alicesmith@example.com","image":"https:\/\/picsum.photos\/id\/375\/300\/300"},{"id":"5","username":"lutsenko","email":"lutsenko@example.com","image":"https:\/\/picsum.photos\/id\/237\/300\/300"}]
```


### 3.9 Завершення роботи


## `docker compose down --volumes`

```
 Container lab6-web-1 Stopping 
 Container lab6-web-1 Stopped 
 Container lab6-web-1 Removing 
 Container lab6-web-1 Removed 
 Container lab6-python-app-1 Stopping 
 Container lab6-php-app-1 Stopping 
 Container lab6-certboot-1 Stopping 
 Container lab6-frontend-build-1 Stopping 
 Container lab6-certboot-1 Stopped 
 Container lab6-certboot-1 Removing 
 Container lab6-frontend-build-1 Stopped 
 Container lab6-frontend-build-1 Removing 
 Container lab6-certboot-1 Removed 
 Container lab6-frontend-build-1 Removed 
 Container lab6-python-app-1 Stopped 
 Container lab6-python-app-1 Removing 
 Container lab6-python-app-1 Removed 
 Container lab6-php-app-1 Stopped 
 Container lab6-php-app-1 Removing 
 Container lab6-php-app-1 Removed 
 Container lab6-mysql-1 Stopping 
 Container lab6-mysql-1 Stopped 
 Container lab6-mysql-1 Removing 
 Container lab6-mysql-1 Removed 
 Volume lab6_frontend-dist Removing 
 Volume lab6_frontend-node-modules Removing 
 Network lab6_default Removing 
 Network lab6_front Removing 
 Volume lab6_certs Removing 
 Volume lab6_db-data Removing 
 Network lab6_back Removing 
 Volume lab6_frontend-dist Removed 
 Volume lab6_certs Removed 
 Volume lab6_frontend-node-modules Removed 
 Volume lab6_db-data Removed 
 Network lab6_front Removed 
 Network lab6_default Removed 
 Network lab6_back Removed 
```


## `docker image rm lab6-python-app`

```
Untagged: lab6-python-app:latest
Deleted: sha256:570a512876cff1d416f6aea29ede8aa12d046923c0619d64fb4adb1789bb05f5
```


## `docker compose ps --all`

```
NAME      IMAGE     COMMAND   SERVICE   CREATED   STATUS    PORTS
```


## `docker volume ls --filter label=com.docker.compose.project=lab6`

```
DRIVER    VOLUME NAME
```


## `rmdir frontend/node_modules frontend/dist`

```
removed frontend/node_modules
removed frontend/dist
```
