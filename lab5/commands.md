# Лабораторна 5 — журнал команд (N = 3, префікс lab5-lutsenko)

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


## `docker info`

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
    Path:     C:\Program Files\Docker\cli-plugins\docker-dhi.exe
  extension: Manages Docker extensions (Docker Inc.)
    Version:  v0.2.32
    Path:     C:\Program Files\Docker\cli-plugins\docker-extension.exe
  init: Creates Docker-related starter files for your project (Docker Inc.)
    Version:  v1.4.1
    Path:     C:\Program Files\Docker\cli-plugins\docker-init.exe
  mcp: Docker MCP Plugin (Docker Inc.)
    Version:  v0.44.3
    Path:     C:\Program Files\Docker\cli-plugins\docker-mcp.exe
  model: Docker Model Runner (Docker Inc.)
    Version:  v1.2.11
    Path:     C:\Program Files\Docker\cli-plugins\docker-model.exe
  offload: Docker Offload (Docker Inc.)
    Version:  v0.8.10
    Path:     C:\Program Files\Docker\cli-plugins\docker-offload.exe
  pass: Docker Pass Secrets Manager Plugin (beta) (Docker Inc.)
    Version:  v0.4.2
    Path:     C:\Program Files\Docker\cli-plugins\docker-pass.exe
  sandbox: "docker sandbox" is deprecated, use Docker Sandboxes instead (Docker Inc.)
    Version:  v0.13.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-sandbox.exe
  scout: Docker Scout (Docker Inc.)
    Version:  v1.28.0
    Path:     C:\Program Files\Docker\cli-plugins\docker-scout.exe

Server:
 Containers: 0
  Running: 0
  Paused: 0
  Stopped: 0
 Images: 3
 Server Version: 29.10.2
 Storage Driver: overlayfs
  driver-type: io.containerd.snapshotter.v1
 Logging Driver: local
 Cgroup Driver: cgroupfs
 Cgroup Version: 2
 Plugins:
  Volume: local
  Network: bridge host ipvlan macvlan null overlay
  Log: awslogs fluentd gcplogs gelf journald json-file local splunk syslog
 CDI spec directories:
  /etc/cdi
  /run/cdi
 Discovered Devices:
  cdi: docker.com/gpu=webgpu
  cdi: nvidia.com/gpu=all
 Swarm: inactive
 Runtimes: nvidia runc io.containerd.runc.v2
 Default Runtime: runc
 Init Binary: docker-init
 containerd version: b7a25261e029d68978bbf290df0a62fc819b3c51
 runc version: v1.5.3-0-g46365c62
 init version: de40ad0
 Security Options:
  seccomp
   Profile: builtin
  cgroupns
 Kernel Version: 6.18.58.1-microsoft-standard-WSL2
 Operating System: Docker Desktop
 OSType: linux
 Architecture: x86_64
 CPUs: 12
 Total Memory: 15.58GiB
 Name: docker-desktop
 ID: 37a3f252-7109-416b-b64f-5bf491fc79ed
 Docker Root Dir: /var/lib/docker
 Debug Mode: false
 HTTP Proxy: http.docker.internal:3128
 HTTPS Proxy: http.docker.internal:3128
 No Proxy: hubproxy.docker.internal
 Labels:
  com.docker.desktop.address=npipe://\\.\pipe\docker_cli
 Experimental: false
 Insecure Registries:
  hubproxy.docker.internal:5555
  127.0.0.0/8
  ::1/128
 Live Restore Enabled: false
 Firewall Backend: iptables
```


## `Get-NetTCPConnection -State Listen -LocalPort 8080,5432 -ErrorAction SilentlyContinue   # PowerShell`

```

LocalAddress LocalPort RemoteAddress RemotePort State  AppliedSetting OwningProcess
------------ --------- ------------- ---------- -----  -------------- -------------
::           5432      ::            0          Listen                6964         
0.0.0.0      5432      0.0.0.0       0          Listen                6964         
```


(порти 8080 і 5432 вільні, якщо вивід порожній)


### 3.2 Збірка образу застосунку


## `docker build -t lab5-app:lab5-lutsenko .`

```
#0 building with "desktop-linux" instance using docker driver

#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 204B done
#1 DONE 0.0s

#2 [internal] load metadata for docker.io/library/python:3.13-slim
#2 DONE 0.7s

#3 [internal] load .dockerignore
#3 transferring context: 79B done
#3 DONE 0.0s

#4 [internal] load build context
#4 transferring context: 63B done
#4 DONE 0.0s

#5 [1/5] FROM docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
#5 resolve docker.io/library/python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7 0.0s done
#5 DONE 0.1s

#6 [4/5] RUN pip install --no-cache-dir -r requirements.txt
#6 CACHED

#7 [2/5] WORKDIR /app
#7 CACHED

#8 [3/5] COPY requirements.txt .
#8 CACHED

#9 [5/5] COPY app.py .
#9 CACHED

#10 exporting to image
#10 exporting layers done
#10 exporting manifest sha256:71d59def8102edf6de88d5cd702401808edb5bf6f3fb18d53a59806b13bf68f8 done
#10 exporting config sha256:398b62a68e8286c77864732b7caeb1d16ee099f1742eaa3a3ebd9606e53c7dcf done
#10 exporting attestation manifest sha256:89223821d0e23a42910cb6cd5d909ab084e878cc7da7e874e0163610cb42f7bf 0.0s done
#10 exporting manifest list sha256:21bd97adb04812c9ec0ba456a26ddb124e0e5ac5fade23ae9512e0684b8b7f5b 0.0s done
#10 naming to docker.io/library/lab5-app:lab5-lutsenko
#10 naming to docker.io/library/lab5-app:lab5-lutsenko done
#10 unpacking to docker.io/library/lab5-app:lab5-lutsenko 0.0s done
#10 DONE 0.2s
```


### 3.3 Архітектура 1


## `docker network inspect $(docker network ls -q) --format '{{.Name}} {{json .IPAM.Config}}'`

```
bridge [{"Subnet":"172.17.0.0/16","Gateway":"172.17.0.1"}]
host null
none null
```


## `docker network create --driver bridge --subnet "172.28.3.0/24" --gateway "172.28.3.1" "public-net-lab5-lutsenko"`

```
aa422c33b7317e198497d9a641f63115630ca1cca18b23a7285206162a80ff93
```


## `docker network create --driver bridge --internal --subnet "172.29.3.0/24" --gateway "172.29.3.1" "private-net-lab5-lutsenko"`

```
da3fb4b7491095a093598d5bec9bbbd35721d6e084d9cfd6f06aa7ebc014011c
```


## `docker volume create "lab5-lutsenko-mysql-data"`

```
lab5-lutsenko-mysql-data
```


## `docker run -d --name "lab5-lutsenko-mysql" --network "private-net-lab5-lutsenko" --network-alias mysql_db --env-file mysql.env -v "lab5-lutsenko-mysql-data:/var/lib/mysql" mysql:8.4`

```
a764159af42345d479d83ec1db7c449425a5aeed0f25686bc5fd4c954cd44728
```


## `docker logs --tail 60 "lab5-lutsenko-mysql"`

```
2026-12-18 19:49:27+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
2026-12-18 19:49:27+00:00 [Note] [Entrypoint]: Switching to dedicated user 'mysql'
2026-12-18 19:49:27+00:00 [Note] [Entrypoint]: Entrypoint script for MySQL Server 8.4.13.1-1.el9 started.
2026-12-18 19:49:28+00:00 [Note] [Entrypoint]: Initializing database files
2026-12-18 19:49:34+00:00 [Note] [Entrypoint]: Database files initialized
2026-12-18 19:49:34+00:00 [Note] [Entrypoint]: Starting temporary server
2026-12-18 19:49:35+00:00 [Note] [Entrypoint]: Temporary server started.
'/var/lib/mysql/mysql.sock' -> '/var/run/mysqld/mysqld.sock'
2026-12-18 19:49:37+00:00 [Note] [Entrypoint]: Creating database lab5
2026-12-18 19:49:37+00:00 [Note] [Entrypoint]: Creating user lab5
2026-12-18 19:49:37+00:00 [Note] [Entrypoint]: Giving user lab5 access to schema lab5

2026-12-18 19:49:37+00:00 [Note] [Entrypoint]: Stopping temporary server
2026-12-18 19:49:39+00:00 [Note] [Entrypoint]: Temporary server stopped

2026-12-18 19:49:39+00:00 [Note] [Entrypoint]: MySQL init process done. Ready for start up.

2026-12-18T19:49:28.019857Z 0 [System] [MY-015017] [Server] MySQL Server Initialization - start.
2026-12-18T19:49:28.021266Z 0 [System] [MY-013169] [Server] /usr/sbin/mysqld (mysqld 8.4.13) initializing of server in progress as process 86
2026-12-18T19:49:28.021268Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
2026-12-18T19:49:28.030398Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
2026-12-18T19:49:28.626820Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
2026-12-18T19:49:31.016444Z 6 [Warning] [MY-010453] [Server] root@localhost is created with an empty password ! Please consider switching off the --initialize-insecure option.
2026-12-18T19:49:33.943970Z 0 [System] [MY-015018] [Server] MySQL Server Initialization - end.
2026-12-18T19:49:34.045040Z 0 [System] [MY-015015] [Server] MySQL Server - start.
2026-12-18T19:49:34.316193Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 141
2026-12-18T19:49:34.316196Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
2026-12-18T19:49:34.334010Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
2026-12-18T19:49:34.861840Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
2026-12-18T19:49:35.339540Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
2026-12-18T19:49:35.339595Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
2026-12-18T19:49:35.345200Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
2026-12-18T19:49:35.364670Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Socket: /var/run/mysqld/mysqlx.sock
2026-12-18T19:49:35.364847Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 0  MySQL Community Server - GPL.
2026-12-18T19:49:37.436973Z 14 [System] [MY-013172] [Server] Received SHUTDOWN from user root. Shutting down mysqld (Version: 8.4.13).
2026-12-18T19:49:38.601020Z 0 [System] [MY-010910] [Server] /usr/sbin/mysqld: Shutdown complete (mysqld 8.4.13)  MySQL Community Server - GPL.
2026-12-18T19:49:38.601062Z 0 [System] [MY-015016] [Server] MySQL Server - end.
2026-12-18T19:49:39.455561Z 0 [System] [MY-015015] [Server] MySQL Server - start.
2026-12-18T19:49:39.711801Z 0 [System] [MY-010116] [Server] /usr/sbin/mysqld (mysqld 8.4.13) starting as process 1
2026-12-18T19:49:39.711806Z 0 [System] [MY-015150] [Server] Server version with update: '8.4.13.1'
2026-12-18T19:49:39.721084Z 1 [System] [MY-013576] [InnoDB] InnoDB initialization has started.
2026-12-18T19:49:40.239467Z 1 [System] [MY-013577] [InnoDB] InnoDB initialization has ended.
2026-12-18T19:49:40.595649Z 0 [Warning] [MY-010068] [Server] CA certificate ca.pem is self signed.
2026-12-18T19:49:40.595740Z 0 [System] [MY-013602] [Server] Channel mysql_main configured to support TLS. Encrypted connections are now supported for this channel.
2026-12-18T19:49:40.605363Z 0 [Warning] [MY-011810] [Server] Insecure configuration for --pid-file: Location '/var/run/mysqld' in the path is accessible to all OS users. Consider choosing a different directory.
2026-12-18T19:49:40.643706Z 0 [System] [MY-011323] [Server] X Plugin ready for connections. Bind-address: '::' port: 33060, socket: /var/run/mysqld/mysqlx.sock
2026-12-18T19:49:40.643894Z 0 [System] [MY-010931] [Server] /usr/sbin/mysqld: ready for connections. Version: '8.4.13'  socket: '/var/run/mysqld/mysqld.sock'  port: 3306  MySQL Community Server - GPL.
```


## `docker exec -i "lab5-lutsenko-mysql" sh -c 'MYSQL_PWD="$MYSQL_PASSWORD" mysql -ulab5 --default-character-set=utf8mb4 lab5' < sql/mysql.sql`

```

```


## `docker exec "lab5-lutsenko-mysql" sh -c 'MYSQL_PWD="$MYSQL_PASSWORD" mysql -ulab5 --default-character-set=utf8mb4 lab5 -e "SELECT * FROM student_record;"'`

```
id	full_name	group_code
1	Луценко Андрій	6.F2.25-пі-с2
```


### 3.4 Застосунок у двох мережах


## `docker create --name "lab5-lutsenko-app-private" --hostname "lab5-lutsenko-app-private" --network "public-net-lab5-lutsenko" --env-file app-private.env -p 127.0.0.1:8080:8080 "lab5-app:lab5-lutsenko"`

```
70a454d66a6321845b846c4b8a5d930ac546a9114d18ed179e8d3d8e73b15156
```


## `docker network connect "private-net-lab5-lutsenko" "lab5-lutsenko-app-private"`

```

```


## `docker start "lab5-lutsenko-app-private"`

```
lab5-lutsenko-app-private
```


Сторінка застосунку (curl) після старту — фрагмент:
```
<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> Луценко Андрій, група 6.F2.25-пі-с2</p>
<p><b>Hostname:</b> lab5-lutsenko-app-private</p>
<p><b>IPv4:</b> lo: 127.0.0.1, eth0: 172.28.3.2, eth1: 172.29.3.3</p>
<p><b>СКБД:</b> mysql</p>
<p><b>Підключення:</b> mysql_db:3306</p>
<h2>student_record</h2>
<table border='1' cellpadding='6'><tr><th>id</th><th>full_name</th><th>group_code</th></tr><tr><td>1</td><td>Луценко Андрій</td><td>6.F2.25-пі-с2</td></tr></table>
</body></html>
```


## `docker network inspect "public-net-lab5-lutsenko" "private-net-lab5-lutsenko"`

```
[
    {
        "Name": "public-net-lab5-lutsenko",
        "Id": "aa422c33b7317e198497d9a641f63115630ca1cca18b23a7285206162a80ff93",
        "Created": "2026-12-18T19:49:26.668511911Z",
        "Scope": "local",
        "Driver": "bridge",
        "EnableIPv4": true,
        "EnableIPv6": false,
        "IPAM": {
            "Driver": "default",
            "Options": {},
            "Config": [
                {
                    "Subnet": "172.28.3.0/24",
                    "Gateway": "172.28.3.1"
                }
            ]
        },
        "Internal": false,
        "Attachable": false,
        "Ingress": false,
        "ConfigFrom": {
            "Network": ""
        },
        "ConfigOnly": false,
        "Options": {
            "com.docker.network.enable_ipv4": "true",
            "com.docker.network.enable_ipv6": "false"
        },
        "Labels": {},
        "Containers": {
            "70a454d66a6321845b846c4b8a5d930ac546a9114d18ed179e8d3d8e73b15156": {
                "Name": "lab5-lutsenko-app-private",
                "EndpointID": "0475c43e85e33035cbafbaf4d3df9047f78b52aa1f3f829963d7d96d0ca22318",
                "MacAddress": "f6:b4:74:48:f6:20",
                "IPv4Address": "172.28.3.2/24",
                "IPv6Address": ""
            }
        },
        "Status": {
            "IPAM": {
                "Subnets": {
                    "172.28.3.0/24": {
                        "IPsInUse": 4,
                        "DynamicIPsAvailable": 252
                    }
                }
            }
        }
    },
    {
        "Name": "private-net-lab5-lutsenko",
        "Id": "da3fb4b7491095a093598d5bec9bbbd35721d6e084d9cfd6f06aa7ebc014011c",
        "Created": "2026-12-18T19:49:26.832527323Z",
        "Scope": "local",
        "Driver": "bridge",
        "EnableIPv4": true,
        "EnableIPv6": false,
        "IPAM": {
            "Driver": "default",
            "Options": {},
            "Config": [
                {
                    "Subnet": "172.29.3.0/24",
                    "Gateway": "172.29.3.1"
                }
            ]
        },
        "Internal": true,
        "Attachable": false,
        "Ingress": false,
        "ConfigFrom": {
            "Network": ""
        },
        "ConfigOnly": false,
        "Options": {
            "com.docker.network.enable_ipv4": "true",
            "com.docker.network.enable_ipv6": "false"
        },
        "Labels": {},
        "Containers": {
            "70a454d66a6321845b846c4b8a5d930ac546a9114d18ed179e8d3d8e73b15156": {
                "Name": "lab5-lutsenko-app-private",
                "EndpointID": "a5c371539f0fb70e1ef4d8afe13a1b3b4044bc2294d1138dcc27f49fafbfd971",
                "MacAddress": "1e:3e:3c:4b:6e:9b",
                "IPv4Address": "172.29.3.3/24",
                "IPv6Address": ""
            },
            "a764159af42345d479d83ec1db7c449425a5aeed0f25686bc5fd4c954cd44728": {
                "Name": "lab5-lutsenko-mysql",
                "EndpointID": "0ce84d0e9aea00743b35aeacd5959f80e5a3db7e24157f931aba59a084ae7f59",
                "MacAddress": "4a:12:1f:b5:7e:43",
                "IPv4Address": "172.29.3.2/24",
                "IPv6Address": ""
            }
        },
        "Status": {
            "IPAM": {
                "Subnets": {
                    "172.29.3.0/24": {
                        "IPsInUse": 5,
                        "DynamicIPsAvailable": 251
                    }
                }
            }
        }
    }
]
```


## `docker network inspect ... --format (імена, Internal, підмережі, контейнери з IPv4)`

```
public-net-lab5-lutsenko  internal=false  [{"Subnet":"172.28.3.0/24","Gateway":"172.28.3.1"}]
    lab5-lutsenko-app-private  172.28.3.2/24
private-net-lab5-lutsenko  internal=true  [{"Subnet":"172.29.3.0/24","Gateway":"172.29.3.1"}]
    lab5-lutsenko-app-private  172.29.3.3/24
    lab5-lutsenko-mysql  172.29.3.2/24
```


## `docker inspect "lab5-lutsenko-app-private" --format '{{json .NetworkSettings.Networks}}'`

```
{"private-net-lab5-lutsenko":{"IPAMConfig":{},"Links":null,"Aliases":[],"DriverOpts":{},"GwPriority":0,"NetworkID":"da3fb4b7491095a093598d5bec9bbbd35721d6e084d9cfd6f06aa7ebc014011c","EndpointID":"a5c371539f0fb70e1ef4d8afe13a1b3b4044bc2294d1138dcc27f49fafbfd971","Gateway":"","IPAddress":"172.29.3.3","MacAddress":"1e:3e:3c:4b:6e:9b","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-lutsenko-app-private","70a454d66a63"]},"public-net-lab5-lutsenko":{"IPAMConfig":null,"Links":null,"Aliases":null,"DriverOpts":null,"GwPriority":0,"NetworkID":"aa422c33b7317e198497d9a641f63115630ca1cca18b23a7285206162a80ff93","EndpointID":"0475c43e85e33035cbafbaf4d3df9047f78b52aa1f3f829963d7d96d0ca22318","Gateway":"172.28.3.1","IPAddress":"172.28.3.2","MacAddress":"f6:b4:74:48:f6:20","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-lutsenko-app-private","70a454d66a63"]}}
```


## `docker inspect "lab5-lutsenko-mysql" --format '{{json .HostConfig.PortBindings}}'`

```
{}
```


## `docker inspect app --format (імена мереж та IPv4)`

```
private-net-lab5-lutsenko 172.29.3.3
public-net-lab5-lutsenko 172.28.3.2
```


### 3.5 Перевірка залежності від приватної мережі


## `docker network disconnect "private-net-lab5-lutsenko" "lab5-lutsenko-app-private"`

```

```


curl після від'єднання private-net (помилка підключення до БД), 4.007998 __CODE__200:
```
<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> Луценко Андрій, група 6.F2.25-пі-с2</p>
<p><b>Hostname:</b> lab5-lutsenko-app-private</p>
<p><b>IPv4:</b> lo: 127.0.0.1, eth0: 172.28.3.2</p>
<p><b>СКБД:</b> mysql</p>
<p><b>Підключення:</b> mysql_db:3306</p>
<h2>student_record</h2>
<p style='color:#b00020'><b>Помилка підключення до БД:</b> OperationalError: (2003, &quot;Can&#x27;t connect to MySQL server on &#x27;mysql_db&#x27; ([Errno -5] No address associated with hostname)&quot;)</p>
</body></html>
```


## `docker network connect "private-net-lab5-lutsenko" "lab5-lutsenko-app-private"`

```

```


curl після повторного підключення, 0.006086 __CODE__200


## `docker stop "lab5-lutsenko-app-private" "lab5-lutsenko-mysql"`

```
lab5-lutsenko-app-private
lab5-lutsenko-mysql
```


### 3.6 Архітектура 2. PostgreSQL у режимі host


## `docker volume create "lab5-lutsenko-postgres-data"`

```
lab5-lutsenko-postgres-data
```


## `docker run -d --name "lab5-lutsenko-postgres" --network host --env-file postgres.env -v "lab5-lutsenko-postgres-data:/var/lib/postgresql/data" postgres:17-alpine`

```
c87e23a720c970eb3d4248130ce647b33453a4943ee4bee2cea4744162741157
```


## `docker logs --tail 60 "lab5-lutsenko-postgres"`

```
The files belonging to this database system will be owned by user "postgres".
This user must also own the server process.

The database cluster will be initialized with locale "en_US.utf8".
The default database encoding has accordingly been set to "UTF8".
The default text search configuration will be set to "english".

Data page checksums are disabled.

fixing permissions on existing directory /var/lib/postgresql/data ... ok
creating subdirectories ... ok
selecting dynamic shared memory implementation ... posix
selecting default "max_connections" ... 100
selecting default "shared_buffers" ... 128MB
selecting default time zone ... UTC
creating configuration files ... ok
running bootstrap script ... ok
performing post-bootstrap initialization ... ok
syncing data to disk ... ok


Success. You can now start the database server using:

    pg_ctl -D /var/lib/postgresql/data -l logfile start

waiting for server to start....2026-12-18 19:50:44.086 UTC [47] LOG:  starting PostgreSQL 17.12 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
2026-12-18 19:50:44.091 UTC [47] LOG:  listening on Unix socket "/run/postgresql/.s.PGSQL.5432"
2026-12-18 19:50:44.107 UTC [50] LOG:  database system was shut down at 2026-12-18 19:50:42 UTC
2026-12-18 19:50:44.115 UTC [47] LOG:  database system is ready to accept connections
 done
server started
CREATE DATABASE


/usr/local/bin/docker-entrypoint.sh: ignoring /docker-entrypoint-initdb.d/*

waiting for server to shut down...2026-12-18 19:50:44.243 UTC [47] LOG:  received fast shutdown request
.2026-12-18 19:50:44.248 UTC [47] LOG:  aborting any active transactions
2026-12-18 19:50:44.250 UTC [47] LOG:  background worker "logical replication launcher" (PID 53) exited with exit code 1
2026-12-18 19:50:44.250 UTC [48] LOG:  shutting down
2026-12-18 19:50:44.255 UTC [48] LOG:  checkpoint starting: shutdown immediate
2026-12-18 19:50:44.853 UTC [48] LOG:  checkpoint complete: wrote 935 buffers (5.7%); 0 WAL file(s) added, 0 removed, 0 recycled; write=0.027 s, sync=0.555 s, total=0.604 s; sync files=301, longest=0.006 s, average=0.002 s; distance=4339 kB, estimate=4339 kB; lsn=0/1942C00, redo lsn=0/1942C00
2026-12-18 19:50:44.862 UTC [47] LOG:  database system is shut down
 done
server stopped

PostgreSQL init process complete; ready for start up.

sh: line 0: locale: not found
2026-12-18 19:50:41.804 UTC [41] WARNING:  no usable system locales were found
initdb: warning: enabling "trust" authentication for local connections
initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.
2026-12-18 19:50:44.972 UTC [1] LOG:  starting PostgreSQL 17.12 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
2026-12-18 19:50:44.972 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
2026-12-18 19:50:44.972 UTC [1] LOG:  listening on IPv6 address "::", port 5432
2026-12-18 19:50:44.982 UTC [1] LOG:  listening on Unix socket "/run/postgresql/.s.PGSQL.5432"
2026-12-18 19:50:44.994 UTC [69] LOG:  database system was shut down at 2026-12-18 19:50:44 UTC
2026-12-18 19:50:45.002 UTC [1] LOG:  database system is ready to accept connections
```


## `docker exec "lab5-lutsenko-postgres" pg_isready -h 127.0.0.1 -p 5432 -U lab5 -d lab5`

```
127.0.0.1:5432 - accepting connections
```


## `docker exec -i "lab5-lutsenko-postgres" psql -U lab5 -d lab5 -v ON_ERROR_STOP=1 < sql/postgres.sql`

```
CREATE TABLE
INSERT 0 1
```


## `docker exec "lab5-lutsenko-postgres" psql -U lab5 -d lab5 -c 'SELECT * FROM student_record;'`

```
 id |   full_name    |  group_code   
----+----------------+---------------
  1 | Луценко Андрій | 6.F2.25-пі-с2
(1 row)
```


### 3.7 Доступ застосунку до PostgreSQL через хост


## `docker create --name "lab5-lutsenko-app-host" --hostname "lab5-lutsenko-app-host" --network "public-net-lab5-lutsenko" --env-file app-host.env --add-host pg_db:host-gateway -p 127.0.0.1:8080:8080 "lab5-app:lab5-lutsenko"`

```
3106184789a267413e4047a2480b3d17325f576eda65d512e443cf12e3f5dab0
```


## `docker start "lab5-lutsenko-app-host"`

```
lab5-lutsenko-app-host
```


Сторінка застосунку (Архітектура 2), curl — фрагмент:
```
<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> Луценко Андрій, група 6.F2.25-пі-с2</p>
<p><b>Hostname:</b> lab5-lutsenko-app-host</p>
<p><b>IPv4:</b> lo: 127.0.0.1, eth0: 172.28.3.2</p>
<p><b>СКБД:</b> postgres</p>
<p><b>Підключення:</b> pg_db:5432</p>
<h2>student_record</h2>
<p style='color:#b00020'><b>Помилка підключення до БД:</b> UnicodeDecodeError: &#x27;utf-8&#x27; codec can&#x27;t decode byte 0xd4 in position 68: invalid continuation byte</p>
</body></html>
```


## `docker inspect "lab5-lutsenko-app-host" --format '{{json .NetworkSettings.Networks}}'`

```
{"public-net-lab5-lutsenko":{"IPAMConfig":null,"Links":null,"Aliases":null,"DriverOpts":null,"GwPriority":0,"NetworkID":"aa422c33b7317e198497d9a641f63115630ca1cca18b23a7285206162a80ff93","EndpointID":"1899493c113abc8ea715fff98560382efc60262663e3621cb387140269efcda9","Gateway":"172.28.3.1","IPAddress":"172.28.3.2","MacAddress":"1a:46:c2:6b:7d:27","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-lutsenko-app-host","3106184789a2"]}}
```


## `docker inspect "lab5-lutsenko-postgres" --format '{{.HostConfig.NetworkMode}}'`

```
host
```


## `docker inspect "lab5-lutsenko-postgres" --format '{{json .HostConfig.PortBindings}}'`

```
{}
```


## `docker exec "lab5-lutsenko-app-host" cat /etc/hosts`

```
127.0.0.1	localhost
::1	localhost ip6-localhost ip6-loopback
fe00::	ip6-localnet
ff00::	ip6-mcastprefix
ff02::1	ip6-allnodes
ff02::2	ip6-allrouters
192.168.65.254	pg_db
fdc4:f303:9324::254	pg_db
172.28.3.2	lab5-lutsenko-app-host
```


## `docker network inspect bridge --format '{{json .IPAM.Config}}'`

```
[{"Subnet":"172.17.0.0/16","Gateway":"172.17.0.1"}]
```


## `Get-NetTCPConnection -State Listen -LocalPort 8080,5432 -ErrorAction SilentlyContinue   # PowerShell`

```

LocalAddress LocalPort  State OwningProcess
------------ ---------  ----- -------------
::                5432 Listen          6964
127.0.0.1         8080 Listen         25792
0.0.0.0           5432 Listen          6964
```


## `docker stop "lab5-lutsenko-postgres"`

```
lab5-lutsenko-postgres
```


curl після зупинки PostgreSQL, 0.059614 __CODE__200:
```
<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> Луценко Андрій, група 6.F2.25-пі-с2</p>
<p><b>Hostname:</b> lab5-lutsenko-app-host</p>
<p><b>IPv4:</b> lo: 127.0.0.1, eth0: 172.28.3.2</p>
<p><b>СКБД:</b> postgres</p>
<p><b>Підключення:</b> pg_db:5432</p>
<h2>student_record</h2>
<p style='color:#b00020'><b>Помилка підключення до БД:</b> UnicodeDecodeError: &#x27;utf-8&#x27; codec can&#x27;t decode byte 0xd4 in position 68: invalid continuation byte</p>
</body></html>
```


## `docker start "lab5-lutsenko-postgres"`

```
lab5-lutsenko-postgres
```


curl після повторного запуску, 0.044786 __CODE__200


### 3.9 Завершення роботи


## `docker stop "lab5-lutsenko-app-host" "lab5-lutsenko-postgres"`

```
lab5-lutsenko-app-host
lab5-lutsenko-postgres
```


## `docker rm "lab5-lutsenko-app-private" "lab5-lutsenko-mysql" "lab5-lutsenko-app-host" "lab5-lutsenko-postgres"`

```
lab5-lutsenko-app-private
lab5-lutsenko-mysql
lab5-lutsenko-app-host
lab5-lutsenko-postgres
```


## `docker network rm "public-net-lab5-lutsenko" "private-net-lab5-lutsenko"`

```
public-net-lab5-lutsenko
private-net-lab5-lutsenko
```


## `docker volume rm "lab5-lutsenko-mysql-data" "lab5-lutsenko-postgres-data"`

```
lab5-lutsenko-mysql-data
lab5-lutsenko-postgres-data
```


### Виміряний час відповіді при помилці БД
- Архітектура 1 (private-net від'єднано): 4.007998 __CODE__200
- Архітектура 2 (PostgreSQL зупинено): 0.059614 __CODE__200

---

## Повторний прогон архітектури 2 (host networking увімкнено в Docker Desktop)

# Лабораторна 5 — Архітектура 2 (повторний прогон)

Команди виконано на хості Windows 11 (Docker Desktop). Нижче — реальний вивід.


### 3.6 Архітектура 2. PostgreSQL у режимі host


## `docker network create --driver bridge --subnet "172.28.3.0/24" --gateway "172.28.3.1" "public-net-lab5-lutsenko"`

```
0eca645760b5fbdeaecb0f21f5aa3a3f537caf0fe0c665dcb462f31c31015bc4
```


## `docker volume create "lab5-lutsenko-postgres-data"`

```
lab5-lutsenko-postgres-data
```


## `docker run -d --name "lab5-lutsenko-postgres" --network host --env-file postgres.env -v "lab5-lutsenko-postgres-data:/var/lib/postgresql/data" postgres:17-alpine`

```
ee1df74825b776675b15a257320ca119cd2e3c18aca7d4433f10062a04a03879
```


## `docker logs --tail 60 "lab5-lutsenko-postgres"`

```
The files belonging to this database system will be owned by user "postgres".
This user must also own the server process.

The database cluster will be initialized with locale "en_US.utf8".
The default database encoding has accordingly been set to "UTF8".
The default text search configuration will be set to "english".

Data page checksums are disabled.

fixing permissions on existing directory /var/lib/postgresql/data ... ok
creating subdirectories ... ok
selecting dynamic shared memory implementation ... posix
selecting default "max_connections" ... 100
selecting default "shared_buffers" ... 128MB
selecting default time zone ... UTC
creating configuration files ... ok
running bootstrap script ... ok
performing post-bootstrap initialization ... ok
syncing data to disk ... ok


Success. You can now start the database server using:

    pg_ctl -D /var/lib/postgresql/data -l logfile start

waiting for server to start....2026-12-18 20:02:39.118 UTC [47] LOG:  starting PostgreSQL 17.12 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
2026-12-18 20:02:39.125 UTC [47] LOG:  listening on Unix socket "/run/postgresql/.s.PGSQL.5432"
2026-12-18 20:02:39.141 UTC [50] LOG:  database system was shut down at 2026-12-18 20:02:37 UTC
2026-12-18 20:02:39.151 UTC [47] LOG:  database system is ready to accept connections
 done
server started
CREATE DATABASE


/usr/local/bin/docker-entrypoint.sh: ignoring /docker-entrypoint-initdb.d/*

waiting for server to shut down...2026-12-18 20:02:39.279 UTC [47] LOG:  received fast shutdown request
.2026-12-18 20:02:39.283 UTC [47] LOG:  aborting any active transactions
2026-12-18 20:02:39.286 UTC [47] LOG:  background worker "logical replication launcher" (PID 53) exited with exit code 1
2026-12-18 20:02:39.286 UTC [48] LOG:  shutting down
2026-12-18 20:02:39.290 UTC [48] LOG:  checkpoint starting: shutdown immediate
2026-12-18 20:02:39.895 UTC [48] LOG:  checkpoint complete: wrote 935 buffers (5.7%); 0 WAL file(s) added, 0 removed, 0 recycled; write=0.030 s, sync=0.552 s, total=0.609 s; sync files=301, longest=0.010 s, average=0.002 s; distance=4339 kB, estimate=4339 kB; lsn=0/1942C00, redo lsn=0/1942C00
2026-12-18 20:02:39.903 UTC [47] LOG:  database system is shut down
 done
server stopped

PostgreSQL init process complete; ready for start up.

sh: line 0: locale: not found
2026-12-18 20:02:36.813 UTC [41] WARNING:  no usable system locales were found
initdb: warning: enabling "trust" authentication for local connections
initdb: hint: You can change this by editing pg_hba.conf or using the option -A, or --auth-local and --auth-host, the next time you run initdb.
2026-12-18 20:02:40.009 UTC [1] LOG:  starting PostgreSQL 17.12 on x86_64-pc-linux-musl, compiled by gcc (Alpine 15.2.0) 15.2.0, 64-bit
2026-12-18 20:02:40.009 UTC [1] LOG:  listening on IPv4 address "0.0.0.0", port 5432
2026-12-18 20:02:40.009 UTC [1] LOG:  listening on IPv6 address "::", port 5432
2026-12-18 20:02:40.019 UTC [1] LOG:  listening on Unix socket "/run/postgresql/.s.PGSQL.5432"
2026-12-18 20:02:40.032 UTC [69] LOG:  database system was shut down at 2026-12-18 20:02:39 UTC
2026-12-18 20:02:40.042 UTC [1] LOG:  database system is ready to accept connections
```


## `docker exec "lab5-lutsenko-postgres" pg_isready -h 127.0.0.1 -p 5432 -U lab5 -d lab5`

```
127.0.0.1:5432 - accepting connections
```


## `docker exec -i "lab5-lutsenko-postgres" psql -U lab5 -d lab5 -v ON_ERROR_STOP=1 < sql/postgres.sql`

```
CREATE TABLE
INSERT 0 1
```


## `docker exec "lab5-lutsenko-postgres" psql -U lab5 -d lab5 -c 'SELECT * FROM student_record;'`

```
 id |   full_name    |  group_code   
----+----------------+---------------
  1 | Луценко Андрій | 6.F2.25-пі-с2
(1 row)
```


### 3.7 Доступ застосунку до PostgreSQL через хост


## `docker create --name "lab5-lutsenko-app-host" --hostname "lab5-lutsenko-app-host" --network "public-net-lab5-lutsenko" --env-file app-host.env --add-host pg_db:host-gateway -p 127.0.0.1:8080:8080 "lab5-app:lab5-lutsenko"`

```
8d5a94c80215e9e1ab463bf455b811a7ba71d9d0186d0b4f09e8dddfd01cffed
```


## `docker start "lab5-lutsenko-app-host"`

```
lab5-lutsenko-app-host
```


Сторінка застосунку (Архітектура 2), curl — фрагмент:
```
<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> Луценко Андрій, група 6.F2.25-пі-с2</p>
<p><b>Hostname:</b> lab5-lutsenko-app-host</p>
<p><b>IPv4:</b> lo: 127.0.0.1, eth0: 172.28.3.2</p>
<p><b>СКБД:</b> postgres</p>
<p><b>Підключення:</b> pg_db:5432</p>
<h2>student_record</h2>
<table border='1' cellpadding='6'><tr><th>id</th><th>full_name</th><th>group_code</th></tr><tr><td>1</td><td>Луценко Андрій</td><td>6.F2.25-пі-с2</td></tr></table>
</body></html>
```


## `docker inspect "lab5-lutsenko-app-host" --format '{{json .NetworkSettings.Networks}}'`

```
{"public-net-lab5-lutsenko":{"IPAMConfig":null,"Links":null,"Aliases":null,"DriverOpts":null,"GwPriority":0,"NetworkID":"0eca645760b5fbdeaecb0f21f5aa3a3f537caf0fe0c665dcb462f31c31015bc4","EndpointID":"54417bb5f6daa30c38e7f0e7ba9f7443b1674a674954bb70367f3fa31fcc5e32","Gateway":"172.28.3.1","IPAddress":"172.28.3.2","MacAddress":"4a:c0:fd:9b:6d:5e","IPPrefixLen":24,"IPv6Gateway":"","GlobalIPv6Address":"","GlobalIPv6PrefixLen":0,"DNSNames":["lab5-lutsenko-app-host","8d5a94c80215"]}}
```


## `docker inspect "lab5-lutsenko-postgres" --format '{{.HostConfig.NetworkMode}}'`

```
host
```


## `docker inspect "lab5-lutsenko-postgres" --format '{{json .HostConfig.PortBindings}}'`

```
{}
```


## `docker exec "lab5-lutsenko-app-host" cat /etc/hosts`

```
127.0.0.1	localhost
::1	localhost ip6-localhost ip6-loopback
fe00::	ip6-localnet
ff00::	ip6-mcastprefix
ff02::1	ip6-allnodes
ff02::2	ip6-allrouters
192.168.65.254	pg_db
fdc4:f303:9324::254	pg_db
172.28.3.2	lab5-lutsenko-app-host
```


## `docker network inspect bridge --format '{{json .IPAM.Config}}'`

```
[{"Subnet":"172.17.0.0/16","Gateway":"172.17.0.1"}]
```


## `Get-NetTCPConnection (5432, 8080)`

```

LocalAddress LocalPort  State OwningProcess
------------ ---------  ----- -------------
::1               5432 Listen         29892
::                5432 Listen         25792
127.0.0.1         8080 Listen         25792
127.0.0.1         5432 Listen         29892
```


## `docker stop "lab5-lutsenko-postgres"`

```
lab5-lutsenko-postgres
```


curl після зупинки PostgreSQL, 0.005064 __CODE__200:
```
<!DOCTYPE html><html lang="uk"><head><meta charset="UTF-8"><title>lab5</title></head>
<body style="font-family:Arial,sans-serif;margin:2rem">
<h1>Лабораторна 5 — Docker networking</h1>
<p><b>Студент:</b> Луценко Андрій, група 6.F2.25-пі-с2</p>
<p><b>Hostname:</b> lab5-lutsenko-app-host</p>
<p><b>IPv4:</b> lo: 127.0.0.1, eth0: 172.28.3.2</p>
<p><b>СКБД:</b> postgres</p>
<p><b>Підключення:</b> pg_db:5432</p>
<h2>student_record</h2>
<p style='color:#b00020'><b>Помилка підключення до БД:</b> OperationalError: connection to server at &quot;pg_db&quot; (192.168.65.254), port 5432 failed: Connection refused
	Is the server running on that host and accepting TCP/IP connections?
connection to server at &quot;pg_db&quot; (fdc4:f303:9324::254), port 5432 failed: Network is unreachable
	Is the server running on that host and accepting TCP/IP connections?
</p>
</body></html>
```


## `docker start "lab5-lutsenko-postgres"`

```
lab5-lutsenko-postgres
```


curl після повторного запуску, 0.012182 __CODE__200


### 3.9 Завершення роботи (архітектура 2)


## `docker stop "lab5-lutsenko-app-host" "lab5-lutsenko-postgres"`

```
lab5-lutsenko-app-host
lab5-lutsenko-postgres
```


## `docker rm "lab5-lutsenko-app-host" "lab5-lutsenko-postgres"`

```
lab5-lutsenko-app-host
lab5-lutsenko-postgres
```


## `docker network rm "public-net-lab5-lutsenko"`

```
public-net-lab5-lutsenko
```


## `docker volume rm "lab5-lutsenko-postgres-data"`

```
lab5-lutsenko-postgres-data
```


### Виміряний час відповіді при помилці БД
- Архітектура 2 (PostgreSQL зупинено): 0.005064 __CODE__200
