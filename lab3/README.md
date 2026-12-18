# Лабораторна робота 3. Створення образів за допомогою Dockerfile

Образ вебсервера lighttpd на основі `ubuntu:24.04`, його публікація в Docker Hub та створення другого образу на основі власного.

| Файл | Призначення |
|---|---|
| `Dockerfile`, `index.html` | образ `14122005/ubuntu-lighttpd:1.0` |
| `page/Dockerfile`, `page/index.html` | образ `14122005/ubuntu-lighttpd:1.1` з персоналізованою сторінкою |
| `.dockerignore` | виключення зайвого з контексту збірки |

Образ у Docker Hub: https://hub.docker.com/r/14122005/ubuntu-lighttpd

```
docker build -t 14122005/ubuntu-lighttpd:1.0 .
docker run -d -p 8080:80 --name andrii-web 14122005/ubuntu-lighttpd:1.0
docker build -t 14122005/ubuntu-lighttpd:1.1 page/
```

Журнал виконаних команд із виводом — у [commands.md](commands.md).
