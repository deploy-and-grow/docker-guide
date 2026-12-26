# 🐳 Docker Commands Cheat Sheet

By [DeployAndGrow](https://www.instagram.com/deploy.and.grow) · Full guide: [README.md](README.md)

## Images

| Command | What it does |
|---|---|
| `docker images` | List images |
| `docker pull <image>:<tag>` | Download an image |
| `docker build -t <name> .` | Build from Dockerfile in current folder |
| `docker rmi <image>` | Remove an image |
| `docker image prune` | Remove dangling images |
| `docker tag <image> <new-name>` | Tag an image |
| `docker push <image>` | Push image to a registry (e.g. Docker Hub) |
| `docker history <image>` | See image layers |
| `docker inspect <image>` | Full image details (JSON) |

## Containers

| Command | What it does |
|---|---|
| `docker run <image>` | Create + start container |
| `docker run -d --name <name> <image>` | Background + named |
| `docker run -it <image> bash` | Interactive shell in a new container |
| `docker run --rm <image>` | Auto-remove container when it exits |
| `docker run -p 8080:80 <image>` | Map host port 8080 → container 80 |
| `docker run -e KEY=value <image>` | Pass environment variable |
| `docker ps` | Running containers |
| `docker ps -a` | All containers |
| `docker stop <name>` | Stop container |
| `docker start <name>` | Start stopped container |
| `docker restart <name>` | Restart container |
| `docker rm <name>` | Remove container |
| `docker rm -f <name>` | Force remove (even if running) |
| `docker logs <name>` | Container logs |
| `docker logs -f --tail 100 <name>` | Follow last 100 log lines |
| `docker exec -it <name> bash` | Shell inside running container |
| `docker inspect <name>` | Full container details (JSON) |
| `docker stats` | Live CPU/RAM usage |
| `docker cp <name>:/path ./local` | Copy file out of container |

## Volumes & Networks

| Command | What it does |
|---|---|
| `docker volume ls` | List volumes |
| `docker volume create <name>` | Create volume |
| `docker volume rm <name>` | Remove volume |
| `docker run -v <volume>:/data <image>` | Mount named volume |
| `docker run -v $(pwd):/app <image>` | Bind-mount current folder |
| `docker network ls` | List networks |
| `docker network create <name>` | Create network |
| `docker run --network <name> <image>` | Join a network |

## Docker Compose

| Command | What it does |
|---|---|
| `docker compose up -d` | Start all services in background |
| `docker compose up --build` | Rebuild images, then start |
| `docker compose ps` | Service status |
| `docker compose logs -f` | Follow all logs |
| `docker compose exec <service> bash` | Shell in a service |
| `docker compose down` | Stop + remove services |
| `docker compose down -v` | Also remove volumes (data deleted!) |

## Cleanup

| Command | What it does |
|---|---|
| `docker system df` | Disk usage by Docker |
| `docker container prune` | Remove stopped containers |
| `docker image prune -a` | Remove all unused images |
| `docker system prune` | Clean containers/networks/dangling images |
| `docker system prune -a --volumes` | Deep clean everything unused (careful!) |

---

**Build • Deploy • Grow** 🚀 · Free tools: https://deploy-and-grow.github.io/devops-daily-challenge/tools/
