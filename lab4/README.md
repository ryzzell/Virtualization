# Лабораторна робота 4. Робота з томами та сховищем даних у Docker

Bind mount, іменовані й анонімні томи, `VOLUME` у Dockerfile, tmpfs, резервне копіювання та відновлення даних тому. Префікс ресурсів — `lab4-lutsenko`.

| Файл | Призначення |
|---|---|
| `html/index.html` | сторінка, що підключається до nginx та Apache через bind mount |
| `Dockerfile.volume` | образ `14122005/ubuntu-lighttpd:2.0` з інструкцією `VOLUME` |
| `mysql.env.example`, `postgres.env.example` | приклади змінних для СКБД (справжні `*.env` не в репозиторії) |

Образ у Docker Hub: https://hub.docker.com/r/14122005/ubuntu-lighttpd

Журнал виконаних команд із виводом — у [commands.md](commands.md).
