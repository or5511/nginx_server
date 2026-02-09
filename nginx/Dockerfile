# As a base image, use Ubuntu 22.04
FROM ubuntu:22.04

# Avoid prompts during installation
ARG DEBIAN_FRONTEND=noninteractive

# Install nginx and after installing, clean up the leftover files to keep image small
RUN apt-get update && apt-get install -y nginx && \
    apt-get install -y openssl && \
    rm -rf /var/lib/apt/lists/* && \
    rm /etc/nginx/sites-enabled/default

# Generate a self signed SSL certificate
RUN openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout /etc/ssl/private/nginx-selfsigned.key \
    -out /etc/ssl/certs/nginx-selfsigned.crt \
    -subj "/C=IL/ST=Israel/L=TelAviv/O=StudentProject/OU=IT/CN=localhost"

COPY ./default.conf /etc/nginx/conf.d/

# Forward logs to docker log collector
RUN ln -sf /dev/stdout /var/log/nginx/access.log \
    && ln -sf /dev/stderr /var/log/nginx/error.log

EXPOSE 8080 8081 443

CMD ["nginx", "-g", "daemon off;"]