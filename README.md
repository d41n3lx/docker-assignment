# Health Guide

**Docker Hub:** https://hub.docker.com/r/d4n13lxg/health-guide

## What my application does
You tick one or more common sicknesses and get general advice and warning signs. It saves your searches and shows the last 5. It is not a prescription. It is built with Python (Flask) and Redis.

## How to build and run it
Start Docker, open a terminal in this folder, and run:

    docker compose build
    docker compose up -d

Then open http://localhost:8080

## How my Docker volume works
The volume `redis-data` is mounted at `/data` in the Redis container. Redis saves the searches there, so they remain after the containers are removed and recreated.

## How my containers communicate
The `web` and `redis` containers are on the same network, `app-net`. The app reaches the database using the name `redis` on port 6379.

## How to start with Docker Compose
- Start: `docker compose up -d`
- Check: `docker compose ps`
- Stop: `docker compose down`

## Screenshots
![Build](screenshots/docker-build.png)
![Images](screenshots/docker-images.png)
![Docker Hub](screenshots/dockerhub-repository.png)
![Volumes](screenshots/docker-volumes.png)
![Network](screenshots/docker-network.png)
![Compose](screenshots/docker-compose.png)
