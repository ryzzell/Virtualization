FROM ubuntu:24.04

LABEL org.opencontainers.image.authors="Луценко Андрій, 6.F2.25-пі-с2" \
      org.opencontainers.image.version="1.0" \
      org.opencontainers.image.title="lab3 ubuntu lighttpd"

RUN apt-get update \
    && apt-get install -y --no-install-recommends lighttpd \
    && rm -rf /var/lib/apt/lists/*

COPY index.html /var/www/html/index.html

EXPOSE 80

CMD ["lighttpd", "-D", "-f", "/etc/lighttpd/lighttpd.conf"]
