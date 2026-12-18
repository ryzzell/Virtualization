# Лабораторна 7 — журнал команд (Docker Swarm в AWS Learner Lab)

Команди виконано з хоста Windows 11 (AWS CLI, ssh/scp) на трьох інстансах EC2 (Ubuntu 24.04, t3.micro). Нижче — реальний вивід.

### 2. Security Group і три інстанси EC2 (через AWS CLI)


## `aws ec2 create-security-group --group-name swarm-sg --description "Docker Swarm lab7" --vpc-id <VPC_ID>`

```
{
    "GroupId": "sg-0d80c0e4eb76ab0b6",
    "Tags": [
        {
            "Key": "Name",
            "Value": "swarm-sg"
        }
    ],
    "SecurityGroupArn": "arn:aws:ec2:us-east-1:<account-id>:security-group/sg-0d80c0e4eb76ab0b6"
}
```


## `aws ec2 authorize-security-group-ingress --group-name swarm-sg --ip-permissions <правила з таблиці 1>`

```
{
    "Return": true,
    "SecurityGroupRules": [
        {
            "SecurityGroupRuleId": "sgr-048edd5e4149b78ec",
            "GroupId": "sg-0d80c0e4eb76ab0b6",
            "GroupOwnerId": "<account-id>",
            "IsEgress": false,
            "IpProtocol": "tcp",
            "FromPort": 22,
            "ToPort": 22,
            "CidrIpv4": "0.0.0.0/0",
            "Description": "SSH",
            "SecurityGroupRuleArn": "arn:aws:ec2:us-east-1:<account-id>:security-group-rule/sgr-048edd5e4149b78ec"
        },
        {
            "SecurityGroupRuleId": "sgr-085e54668c05652ee",
            "GroupId": "sg-0d80c0e4eb76ab0b6",
            "GroupOwnerId": "<account-id>",
            "IsEgress": false,
            "IpProtocol": "tcp",
            "FromPort": 80,
            "ToPort": 80,
            "CidrIpv4": "0.0.0.0/0",
            "Description": "HTTP proxy",
            "SecurityGroupRuleArn": "arn:aws:ec2:us-east-1:<account-id>:security-group-rule/sgr-085e54668c05652ee"
        },
        {
            "SecurityGroupRuleId": "sgr-089b76a2ea8791735",
            "GroupId": "sg-0d80c0e4eb76ab0b6",
            "GroupOwnerId": "<account-id>",
            "IsEgress": false,
            "IpProtocol": "tcp",
            "FromPort": 2377,
            "ToPort": 2377,
            "ReferencedGroupInfo": {
                "GroupId": "sg-0d80c0e4eb76ab0b6",
                "UserId": "<account-id>"
            },
            "Description": "Swarm management",
            "SecurityGroupRuleArn": "arn:aws:ec2:us-east-1:<account-id>:security-group-rule/sgr-089b76a2ea8791735"
        },
        {
            "SecurityGroupRuleId": "sgr-08a8fc421c8aa5a6c",
            "GroupId": "sg-0d80c0e4eb76ab0b6",
            "GroupOwnerId": "<account-id>",
            "IsEgress": false,
            "IpProtocol": "tcp",
            "FromPort": 7946,
            "ToPort": 7946,
            "ReferencedGroupInfo": {
                "GroupId": "sg-0d80c0e4eb76ab0b6",
                "UserId": "<account-id>"
            },
            "Description": "Swarm gossip tcp",
            "SecurityGroupRuleArn": "arn:aws:ec2:us-east-1:<account-id>:security-group-rule/sgr-08a8fc421c8aa5a6c"
        },
        {
            "SecurityGroupRuleId": "sgr-0bd2b1183eca36288",
            "GroupId": "sg-0d80c0e4eb76ab0b6",
            "GroupOwnerId": "<account-id>",
            "IsEgress": false,
            "IpProtocol": "udp",
            "FromPort": 7946,
            "ToPort": 7946,
            "ReferencedGroupInfo": {
                "GroupId": "sg-0d80c0e4eb76ab0b6",
                "UserId": "<account-id>"
            },
            "Description": "Swarm gossip udp",
            "SecurityGroupRuleArn": "arn:aws:ec2:us-east-1:<account-id>:security-group-rule/sgr-0bd2b1183eca36288"
        },
        {
            "SecurityGroupRuleId": "sgr-0d6146a12900f8c33",
            "GroupId": "sg-0d80c0e4eb76ab0b6",
            "GroupOwnerId": "<account-id>",
            "IsEgress": false,
            "IpProtocol": "udp",
            "FromPort": 4789,
            "ToPort": 4789,
            "ReferencedGroupInfo": {
                "GroupId": "sg-0d80c0e4eb76ab0b6",
                "UserId": "<account-id>"
            },
            "Description": "Overlay VXLAN",
            "SecurityGroupRuleArn": "arn:aws:ec2:us-east-1:<account-id>:security-group-rule/sgr-0d6146a12900f8c33"
        }
    ]
}
```


## `aws ec2 describe-security-group-rules (swarm-sg)`

```
-------------------------------------------
|       DescribeSecurityGroupRules        |
+------+--------+-------------------------+
| Port | Proto  |         Source          |
+------+--------+-------------------------+
|  22  |  tcp   |  0.0.0.0/0              |
|  80  |  tcp   |  0.0.0.0/0              |
|  2377|  tcp   |  sg-0d80c0e4eb76ab0b6   |
|  7946|  tcp   |  sg-0d80c0e4eb76ab0b6   |
|  4789|  udp   |  sg-0d80c0e4eb76ab0b6   |
|  7946|  udp   |  sg-0d80c0e4eb76ab0b6   |
+------+--------+-------------------------+
```


Створено пару ключів lab7-swarm-key; приватний ключ збережено поза репозиторієм (~/.ssh/lab7-swarm-key.pem), права обмежено на читання власником.


## `aws ec2 run-instances --image-id <UBUNTU_24.04_AMI> --instance-type t3.micro --count 3 --key-name lab7-swarm-key --security-group-ids <swarm-sg> --user-data file://user-data.sh`

```
[
    "i-099880344ae44bb69",
    "i-0017a17682c1417b4",
    "i-0da39af84b7b454ec"
]
```


## `aws ec2 create-tags --resources i-099880344ae44bb69 --tags Key=Name,Value=lab7-manager-1`

```

```


## `aws ec2 create-tags --resources i-0017a17682c1417b4 --tags Key=Name,Value=lab7-worker-1`

```

```


## `aws ec2 create-tags --resources i-0da39af84b7b454ec --tags Key=Name,Value=lab7-worker-2`

```

```


## `aws ec2 wait instance-status-ok --instance-ids <3 інстанси>`

```

```


## `aws ec2 describe-instances (три інстанси)`

```
------------------------------------------------------------------------------
|                              DescribeInstances                             |
+----------------+----------------+-----------------+-----------+------------+
|      Name      |   PrivateIP    |    PublicIP     |   State   |   Type     |
+----------------+----------------+-----------------+-----------+------------+
|  lab7-worker-2 |  172.31.24.24  |  34.228.17.159  |  running  |  t3.micro  |
|  lab7-worker-1 |  172.31.23.232 |  54.208.181.103 |  running  |  t3.micro  |
|  lab7-manager-1|  172.31.31.169 |  100.59.205.169 |  running  |  t3.micro  |
+----------------+----------------+-----------------+-----------+------------+
```

### 2. Підключення та перевірка Docker на вузлах


#### lab7-manager-1 (100.59.205.169)


## `ssh ubuntu@100.59.205.169 "cloud-init status --wait"`

```
status: done
Warning: Permanently added '100.59.205.169' (ED25519) to the list of known hosts.
```


## `ssh ubuntu@100.59.205.169 "ls -l /var/tmp/docker-ready"`

```
-rw-r--r-- 1 root root 0 Dec 18 22:25 /var/tmp/docker-ready
```


## `ssh ubuntu@100.59.205.169 "id -nG | grep -w docker"`

```
ubuntu adm cdrom sudo dip lxd docker
```


## `ssh ubuntu@100.59.205.169 "docker --version"`

```
Docker version 29.10.2, build 57d3ebd
```


## `ssh ubuntu@100.59.205.169 "docker ps"`

```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```


#### lab7-worker-1 (54.208.181.103)


## `ssh ubuntu@54.208.181.103 "cloud-init status --wait"`

```
status: done
Warning: Permanently added '54.208.181.103' (ED25519) to the list of known hosts.
```


## `ssh ubuntu@54.208.181.103 "ls -l /var/tmp/docker-ready"`

```
-rw-r--r-- 1 root root 0 Dec 18 22:25 /var/tmp/docker-ready
```


## `ssh ubuntu@54.208.181.103 "id -nG | grep -w docker"`

```
ubuntu adm cdrom sudo dip lxd docker
```


## `ssh ubuntu@54.208.181.103 "docker --version"`

```
Docker version 29.10.2, build 57d3ebd
```


## `ssh ubuntu@54.208.181.103 "docker ps"`

```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```


#### lab7-worker-2 (34.228.17.159)


## `ssh ubuntu@34.228.17.159 "cloud-init status --wait"`

```
status: done
Warning: Permanently added '34.228.17.159' (ED25519) to the list of known hosts.
```


## `ssh ubuntu@34.228.17.159 "ls -l /var/tmp/docker-ready"`

```
-rw-r--r-- 1 root root 0 Dec 18 22:25 /var/tmp/docker-ready
```


## `ssh ubuntu@34.228.17.159 "id -nG | grep -w docker"`

```
ubuntu adm cdrom sudo dip lxd docker
```


## `ssh ubuntu@34.228.17.159 "docker --version"`

```
Docker version 29.10.2, build 57d3ebd
```


## `ssh ubuntu@34.228.17.159 "docker ps"`

```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```


### 3. Ініціалізація кластера Docker Swarm


## `ssh ubuntu@100.59.205.169 "PRIVATE_IP=$(hostname -I | awk '{print $1}'); echo $PRIVATE_IP"`

```
172.31.31.169
```


## `ssh ubuntu@100.59.205.169 "docker swarm init --advertise-addr $PRIVATE_IP"`

```
Swarm initialized: current node (rs094290w3t1mb7aubp7k064g) is now a manager.

To add a worker to this swarm, run the following command:

    docker swarm join --token <WORKER_TOKEN> 172.31.31.169:2377

To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.
```


## `ssh ubuntu@54.208.181.103 "docker swarm join --token <WORKER_TOKEN> 172.31.31.169:2377"`

```
This node joined a swarm as a worker.
```


## `ssh ubuntu@34.228.17.159 "docker swarm join --token <WORKER_TOKEN> 172.31.31.169:2377"`

```
This node joined a swarm as a worker.
```


## `ssh ubuntu@100.59.205.169 "docker node ls"`

```
ID                            HOSTNAME           STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION
7c70rtwhpoic0cv8brilwgq8q     ip-172-31-23-232   Ready     Active                          29.10.2
6ngtah4ap88kn11h86ax8kab7     ip-172-31-24-24    Ready     Active                          29.10.2
rs094290w3t1mb7aubp7k064g *   ip-172-31-31-169   Ready     Active         Leader           29.10.2
```


### 4. Файли застосунку та стек


## `ssh ubuntu@100.59.205.169 "mkdir -p ~/lab7"`

```

```


## `scp compose.yaml nginx.conf app.py ubuntu@100.59.205.169:~/lab7/`

```

```


### 5. Розгортання стеку та перевірка Routing Mesh і балансування Nginx


## `ssh ubuntu@100.59.205.169 "cd ~/lab7 && docker stack deploy -c compose.yaml lab7"`

```
Creating network lab7_app-net
Creating config lab7_nginx_conf
Creating config lab7_app_py
Creating service lab7_proxy
Creating service lab7_web
Creating service lab7_redis
Since --detach=false was not specified, tasks will be created in the background.
In a future release, --detach=false will become the default.
```


## `ssh ubuntu@100.59.205.169 "docker stack services lab7"`

```
ID             NAME         MODE         REPLICAS   IMAGE                PORTS
of2i690o1r03   lab7_proxy   replicated   1/1        nginx:1.28-alpine    *:80->80/tcp
x6qyvrfqoe84   lab7_redis   replicated   1/1        redis:7.4-alpine     
vgx3a212no74   lab7_web     replicated   2/2        python:3.12-alpine   
```


## `ssh ubuntu@100.59.205.169 "docker service ps --no-trunc lab7_proxy"`

```
ID                          NAME           IMAGE                                                                                       NODE               DESIRED STATE   CURRENT STATE            ERROR     PORTS
2iayak1dwuc51a5fdzztkkee4   lab7_proxy.1   nginx:1.28-alpine@sha256:a8b39bd9cf0f83869a2162827a0caf6137ddf759d50a171451b335cecc87d236   ip-172-31-31-169   Running         Running 13 seconds ago             
```


## `ssh ubuntu@100.59.205.169 "docker service ps --no-trunc lab7_web"`

```
ID                          NAME         IMAGE                                                                                        NODE               DESIRED STATE   CURRENT STATE            ERROR     PORTS
s5mu0rgajliij3pefd4j6vhrx   lab7_web.1   python:3.12-alpine@sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc   ip-172-31-24-24    Running         Running 16 seconds ago             
019dsp7xt7kbqkh5mxopudkz9   lab7_web.2   python:3.12-alpine@sha256:3ed2b2d6f92e4b4fce1ae0ea0e6759f05799626387ec288962e947565ab7d3dc   ip-172-31-23-232   Running         Running 16 seconds ago             
```


## `ssh ubuntu@100.59.205.169 "docker service ps --no-trunc lab7_redis"`

```
ID                          NAME           IMAGE                                                                                      NODE               DESIRED STATE   CURRENT STATE            ERROR     PORTS
ulbsp276j3jri3qtddypwhx0x   lab7_redis.1   redis:7.4-alpine@sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe   ip-172-31-31-169   Running         Running 17 seconds ago             
```


Вузол без репліки lab7_web: lab7-manager-1 (100.59.205.169).


## `curl -I http://100.59.205.169/`

```
HTTP/1.1 501 Unsupported method ('HEAD')
Server: nginx/1.28.3
Date: Fri, 18 Dec 2026 22:30:04 GMT
Content-Type: text/html;charset=utf-8
Content-Length: 357
Connection: keep-alive
X-Proxy-Node: 43a088a3a6ae
```


for i in 1 2 3 4 5 6; do curl -s http://100.59.205.169/; done
```
version=1.0 node=ip-172-31-24-24 container=729447b79f1a hits=2 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=729447b79f1a hits=3 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-23-232 container=786f00dad6ce hits=4 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-23-232 container=786f00dad6ce hits=5 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=729447b79f1a hits=6 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=729447b79f1a hits=7 student=Луценко Андрій group=6.F2.25-пі-с2
```


### 6. Дренаж вузла (drain)


## `ssh ubuntu@100.59.205.169 "docker node update --availability drain ip-172-31-23-232"`

```
ip-172-31-23-232
```


## `ssh ubuntu@100.59.205.169 "docker node ls"`

```
ID                            HOSTNAME           STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION
7c70rtwhpoic0cv8brilwgq8q     ip-172-31-23-232   Ready     Drain                           29.10.2
6ngtah4ap88kn11h86ax8kab7     ip-172-31-24-24    Ready     Active                          29.10.2
rs094290w3t1mb7aubp7k064g *   ip-172-31-31-169   Ready     Active         Leader           29.10.2
```


## `ssh ubuntu@100.59.205.169 "docker service ps lab7_web"`

```
ID             NAME             IMAGE                NODE               DESIRED STATE   CURRENT STATE                ERROR     PORTS
s5mu0rgajlii   lab7_web.1       python:3.12-alpine   ip-172-31-24-24    Running         Running about a minute ago             
hv4u6esxs63e   lab7_web.2       python:3.12-alpine   ip-172-31-31-169   Running         Running 10 seconds ago                 
019dsp7xt7kb    \_ lab7_web.2   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown 10 seconds ago                
```


Відповіді після дренажу:
```
version=1.0 node=ip-172-31-24-24 container=729447b79f1a hits=14 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-31-169 container=d9936c9da452 hits=15 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=729447b79f1a hits=16 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-31-169 container=d9936c9da452 hits=17 student=Луценко Андрій group=6.F2.25-пі-с2
```


## `ssh ubuntu@100.59.205.169 "docker node update --availability active ip-172-31-23-232"`

```
ip-172-31-23-232
```


## `ssh ubuntu@100.59.205.169 "docker node ls"`

```
ID                            HOSTNAME           STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION
7c70rtwhpoic0cv8brilwgq8q     ip-172-31-23-232   Ready     Active                          29.10.2
6ngtah4ap88kn11h86ax8kab7     ip-172-31-24-24    Ready     Active                          29.10.2
rs094290w3t1mb7aubp7k064g *   ip-172-31-31-169   Ready     Active         Leader           29.10.2
```


### 7. Масштабування, поступове оновлення та відкат


## `ssh ubuntu@100.59.205.169 "docker service scale lab7_web=4"`

```
lab7_web scaled to 4
overall progress: 0 out of 4 tasks
1/4:  
2/4:  
3/4:  
4/4:  
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 4 out of 4 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Service lab7_web converged
```


## `ssh ubuntu@100.59.205.169 "docker service ps lab7_web"`

```
ID             NAME             IMAGE                NODE               DESIRED STATE   CURRENT STATE                ERROR     PORTS
s5mu0rgajlii   lab7_web.1       python:3.12-alpine   ip-172-31-24-24    Running         Running about a minute ago             
hv4u6esxs63e   lab7_web.2       python:3.12-alpine   ip-172-31-31-169   Running         Running 40 seconds ago                 
019dsp7xt7kb    \_ lab7_web.2   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown 40 seconds ago                
ski9zkihr4ey   lab7_web.3       python:3.12-alpine   ip-172-31-23-232   Running         Running 17 seconds ago                 
keu7nvz7jcpf   lab7_web.4       python:3.12-alpine   ip-172-31-23-232   Running         Running 17 seconds ago                 
```


## `ssh ubuntu@100.59.205.169 "docker service update --env-add APP_VERSION=2.0 lab7_web"`

```
lab7_web
overall progress: 0 out of 4 tasks
1/4:  
2/4:  
3/4:  
4/4:  
overall progress: 0 out of 4 tasks
overall progress: 0 out of 4 tasks
overall progress: 0 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 1 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 2 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 3 out of 4 tasks
overall progress: 4 out of 4 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Service lab7_web converged
```


## `ssh ubuntu@100.59.205.169 "docker service ps lab7_web"`

```
ID             NAME             IMAGE                NODE               DESIRED STATE   CURRENT STATE                 ERROR     PORTS
jmxp9pqqlr7c   lab7_web.1       python:3.12-alpine   ip-172-31-23-232   Running         Running 28 seconds ago                  
s5mu0rgajlii    \_ lab7_web.1   python:3.12-alpine   ip-172-31-24-24    Shutdown        Shutdown 15 seconds ago                 
yvoivz165yrk   lab7_web.2       python:3.12-alpine   ip-172-31-23-232   Running         Running 17 seconds ago                  
hv4u6esxs63e    \_ lab7_web.2   python:3.12-alpine   ip-172-31-31-169   Shutdown        Shutdown 4 seconds ago                  
019dsp7xt7kb    \_ lab7_web.2   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown about a minute ago             
ldaw3evgq96l   lab7_web.3       python:3.12-alpine   ip-172-31-24-24    Running         Running 23 seconds ago                  
ski9zkihr4ey    \_ lab7_web.3   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown 9 seconds ago                  
i68s4sevenvh   lab7_web.4       python:3.12-alpine   ip-172-31-24-24    Running         Running 34 seconds ago                  
keu7nvz7jcpf    \_ lab7_web.4   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown 21 seconds ago                 
```


Відповіді після оновлення:
```
version=2.0 node=ip-172-31-24-24 container=36de2d709f96 hits=18 student=Луценко Андрій group=6.F2.25-пі-с2
version=2.0 node=ip-172-31-23-232 container=6ce2d76f4d55 hits=19 student=Луценко Андрій group=6.F2.25-пі-с2
version=2.0 node=ip-172-31-24-24 container=33299133f03c hits=20 student=Луценко Андрій group=6.F2.25-пі-с2
version=2.0 node=ip-172-31-24-24 container=36de2d709f96 hits=21 student=Луценко Андрій group=6.F2.25-пі-с2
```


## `ssh ubuntu@100.59.205.169 "docker service rollback lab7_web"`

```
lab7_web
rollback: manually requested rollback
overall progress: rolling back update: 0 out of 4 tasks
1/4:  
2/4:  
3/4:  
4/4:  
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 0 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 1 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 2 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 3 out of 4 tasks
overall progress: rolling back update: 4 out of 4 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Service lab7_web converged
```


## `ssh ubuntu@100.59.205.169 "docker service ps lab7_web"`

```
ID             NAME             IMAGE                NODE               DESIRED STATE   CURRENT STATE                 ERROR     PORTS
tu3gkby8aw3r   lab7_web.1       python:3.12-alpine   ip-172-31-23-232   Running         Running 36 seconds ago                  
jmxp9pqqlr7c    \_ lab7_web.1   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown 36 seconds ago                 
s5mu0rgajlii    \_ lab7_web.1   python:3.12-alpine   ip-172-31-24-24    Shutdown        Shutdown about a minute ago             
oydnno02gtba   lab7_web.2       python:3.12-alpine   ip-172-31-31-169   Running         Running about a minute ago              
yvoivz165yrk    \_ lab7_web.2   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown about a minute ago             
hv4u6esxs63e    \_ lab7_web.2   python:3.12-alpine   ip-172-31-31-169   Shutdown        Shutdown about a minute ago             
019dsp7xt7kb    \_ lab7_web.2   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown 2 minutes ago                  
ffa8wyjs2l3k   lab7_web.3       python:3.12-alpine   ip-172-31-24-24    Running         Running 22 seconds ago                  
ldaw3evgq96l    \_ lab7_web.3   python:3.12-alpine   ip-172-31-24-24    Shutdown        Shutdown 23 seconds ago                 
ski9zkihr4ey    \_ lab7_web.3   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown about a minute ago             
alb73s6ds7m9   lab7_web.4       python:3.12-alpine   ip-172-31-23-232   Running         Running 50 seconds ago                  
i68s4sevenvh    \_ lab7_web.4   python:3.12-alpine   ip-172-31-24-24    Shutdown        Shutdown 50 seconds ago                 
keu7nvz7jcpf    \_ lab7_web.4   python:3.12-alpine   ip-172-31-23-232   Shutdown        Shutdown about a minute ago             
```


for i in 1 2 3 4; do curl -s http://100.59.205.169/; done
```
version=1.0 node=ip-172-31-31-169 container=bf2337f0ed04 hits=23 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=b943194c866b hits=24 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=b943194c866b hits=25 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-23-232 container=9302e50cfe78 hits=26 student=Луценко Андрій group=6.F2.25-пі-с2
```

### Повторне зняття знімків 5 і 8 (браузер)


## `ssh ubuntu@100.59.205.169 "docker service scale lab7_web=2"`

```
lab7_web scaled to 2
overall progress: 0 out of 2 tasks
1/2:  
2/2:  
overall progress: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 4 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 4 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 4 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 4 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 4 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 3 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 3 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 3 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 3 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 3 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 2 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 2 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 2 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 2 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 2 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 1 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 1 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 1 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 1 seconds to verify that tasks are stable...
overall progress: 2 out of 2 tasks
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Service lab7_web converged
```


## `ssh ubuntu@100.59.205.169 "docker service ps lab7_web --filter desired-state=running"`

```
ID             NAME         IMAGE                NODE               DESIRED STATE   CURRENT STATE                ERROR     PORTS
tu3gkby8aw3r   lab7_web.1   python:3.12-alpine   ip-172-31-23-232   Running         Running about a minute ago             
oydnno02gtba   lab7_web.2   python:3.12-alpine   ip-172-31-31-169   Running         Running 2 minutes ago                  
```


Вузол без репліки lab7_web: lab7-worker-2 (34.228.17.159).


## `ssh ubuntu@100.59.205.169 "docker service update --env-add APP_VERSION=2.0 lab7_web"`

```
lab7_web
overall progress: 0 out of 2 tasks
1/2:  
2/2:  
overall progress: 0 out of 2 tasks
overall progress: 0 out of 2 tasks
overall progress: 0 out of 2 tasks
overall progress: 0 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 1 out of 2 tasks
overall progress: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Service lab7_web converged
```


Відповіді після оновлення:
```
version=2.0 node=ip-172-31-23-232 container=a6f095d8156d hits=33 student=Луценко Андрій group=6.F2.25-пі-с2
version=2.0 node=ip-172-31-23-232 container=a6f095d8156d hits=34 student=Луценко Андрій group=6.F2.25-пі-с2
version=2.0 node=ip-172-31-24-24 container=206683c011b2 hits=35 student=Луценко Андрій group=6.F2.25-пі-с2
version=2.0 node=ip-172-31-24-24 container=206683c011b2 hits=36 student=Луценко Андрій group=6.F2.25-пі-с2
```


## `ssh ubuntu@100.59.205.169 "docker service rollback lab7_web"`

```
lab7_web
rollback: manually requested rollback
overall progress: rolling back update: 0 out of 2 tasks
1/2:  
2/2:  
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 0 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 1 out of 2 tasks
overall progress: rolling back update: 2 out of 2 tasks
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 5 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 4 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 3 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 2 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Waiting 1 seconds to verify that tasks are stable...
verify: Service lab7_web converged
```


Після відкату:
```
version=1.0 node=ip-172-31-23-232 container=27155a086cbb hits=38 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-23-232 container=27155a086cbb hits=39 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-24-24 container=1e861bef7b6f hits=40 student=Луценко Андрій group=6.F2.25-пі-с2
version=1.0 node=ip-172-31-23-232 container=27155a086cbb hits=41 student=Луценко Андрій group=6.F2.25-пі-с2
```

### 8. Завершення роботи з ресурсами


## `ssh ubuntu@100.59.205.169 "docker stack rm lab7"`

```
Removing service lab7_proxy
Removing service lab7_redis
Removing service lab7_web
Removing config lab7_app_py
Removing config lab7_nginx_conf
Removing network lab7_app-net
```


## `ssh ubuntu@100.59.205.169 "docker stack ls"`

```
NAME      SERVICES
```


## `ssh ubuntu@100.59.205.169 "docker service ls"`

```
ID        NAME      MODE      REPLICAS   IMAGE     PORTS
```


## `ssh ubuntu@54.208.181.103 "docker swarm leave"`

```
Node left the swarm.
```


## `ssh ubuntu@34.228.17.159 "docker swarm leave"`

```
Node left the swarm.
```


## `ssh ubuntu@100.59.205.169 "docker swarm leave --force"`

```
Node left the swarm.
```


## `aws ec2 terminate-instances --instance-ids <lab7-manager-1> <lab7-worker-1> <lab7-worker-2>`

```
{
    "TerminatingInstances": [
        {
            "InstanceId": "i-0da39af84b7b454ec",
            "CurrentState": {
                "Code": 32,
                "Name": "shutting-down"
            },
            "PreviousState": {
                "Code": 16,
                "Name": "running"
            }
        },
        {
            "InstanceId": "i-0017a17682c1417b4",
            "CurrentState": {
                "Code": 32,
                "Name": "shutting-down"
            },
            "PreviousState": {
                "Code": 16,
                "Name": "running"
            }
        },
        {
            "InstanceId": "i-099880344ae44bb69",
            "CurrentState": {
                "Code": 32,
                "Name": "shutting-down"
            },
            "PreviousState": {
                "Code": 16,
                "Name": "running"
            }
        }
    ]
}
```


## `aws ec2 wait instance-terminated`

```

```


## `aws ec2 describe-instances (стан після видалення)`

```
----------------------------------
|        DescribeInstances       |
+-----------------+--------------+
|      Name       |    State     |
+-----------------+--------------+
|  lab7-worker-2  |  terminated  |
|  lab7-worker-1  |  terminated  |
|  lab7-manager-1 |  terminated  |
+-----------------+--------------+
```


## `aws ec2 delete-security-group --group-id <swarm-sg>`

```
{
    "Return": true,
    "GroupId": "sg-0d80c0e4eb76ab0b6"
}
```


## `aws ec2 delete-key-pair --key-name lab7-swarm-key`

```
{
    "Return": true,
    "KeyPairId": "key-0a5519bf4120f26fc"
}
```


Тимчасову пару ключів видалено з AWS, приватний ключ видалено з комп’ютера; в репозиторій .pem не потрапляв.
