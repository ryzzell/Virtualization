

### 3.7 Завершення роботи з ресурсами


## `docker stop andrii-ecr`

```
andrii-ecr
```


## `docker rm andrii-ecr`

```
andrii-ecr
```


## `docker ps -a`

```
CONTAINER ID   IMAGE     COMMAND   CREATED   STATUS    PORTS     NAMES
```


## `docker rmi "$LAB_ECR_IMAGE"`

```
Untagged: <account-id>.dkr.ecr.us-east-1.amazonaws.com/lab3-andrii-ubuntu-lighttpd:1.1
```


## `docker rmi 14122005/ubuntu-lighttpd:1.1 14122005/ubuntu-lighttpd:1.0`

```
Untagged: 14122005/ubuntu-lighttpd:1.1
Deleted: sha256:e40e1952ca758fe1c806ceab53a8e1c6b5550e59955c8e5542d031c38eddab7a
Untagged: 14122005/ubuntu-lighttpd:1.0
Deleted: sha256:d639ac5e9135a60340e9d0ee7253c5e6de96737558394ad132eff95e76994c81
```


## `docker images`

```
IMAGE                          ID             DISK USAGE   CONTENT SIZE   EXTRA
14122005/ubuntu-lighttpd:2.0   7c5692714224        120MB         30.3MB        
alpine/openssl:3.5.9           b5d60ce9b9a3       22.8MB         6.69MB        
alpine:3.22                    49340b346798       12.9MB         3.88MB        
httpd:2.4-alpine               5f1037c652ae       98.4MB         22.2MB        
lab5-app:lab5-lutsenko         21bd97adb048        208MB         51.5MB        
mysql:8.4                      2eefa3710282        1.1GB          247MB        
nginx:1.28                     146adea4768b        240MB         65.8MB        
nginx:1.28-alpine              a8b39bd9cf0f       93.4MB         26.9MB        
node:24-alpine                 deb5d6677935        244MB         63.2MB        
postgres:17-alpine             84962f84a57f        439MB          121MB        
python:3.12-slim               5b5fe805d367        179MB         45.4MB        
webdevops/php-apache:8.4       ad298fb1a4ff       1.74GB          439MB        
```


## `aws ecr batch-delete-image --region "$AWS_REGION" --repository-name "$LAB_ECR_REPOSITORY" --image-ids imageTag=1.1`

```
{
    "imageIds": [
        {
            "imageDigest": "sha256:e40e1952ca758fe1c806ceab53a8e1c6b5550e59955c8e5542d031c38eddab7a",
            "imageTag": "1.1"
        }
    ],
    "failures": []
}
```


## `aws ecr delete-repository --region "$AWS_REGION" --repository-name "$LAB_ECR_REPOSITORY"`

```

An error occurred (RepositoryNotEmptyException) when calling the DeleteRepository operation: The repository with name 'lab3-andrii-ubuntu-lighttpd' in registry with id '<account-id>' cannot be deleted because it still contains images
```

Репозиторій містить також untagged-маніфести (дочірні образи індексу 1.1), тому видалення виконано з `--force`:

## `aws ecr delete-repository --region "$AWS_REGION" --repository-name "$LAB_ECR_REPOSITORY" --force`

```
{
    "repository": {
        "repositoryArn": "arn:aws:ecr:us-east-1:<account-id>:repository/lab3-andrii-ubuntu-lighttpd",
        "registryId": "<account-id>",
        "repositoryName": "lab3-andrii-ubuntu-lighttpd",
        "repositoryUri": "<account-id>.dkr.ecr.us-east-1.amazonaws.com/lab3-andrii-ubuntu-lighttpd",
        "createdAt": 1797632275.79,
        "imageTagMutability": "MUTABLE"
    }
}
```


## `docker logout "$LAB_ECR_REGISTRY"`

```
Removing login credentials for <account-id>.dkr.ecr.us-east-1.amazonaws.com
```
