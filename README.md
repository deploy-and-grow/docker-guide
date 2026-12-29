# 🐳 Complete Docker Guide for Beginners

> **Build • Deploy • Grow** — by [DeployAndGrow](https://www.instagram.com/deploy.and.grow)

Everything you need to start with Docker: what it is, how to **download and set it up on Windows, macOS, and Linux**, your first container, Dockerfile, volumes, networks, Docker Compose, **every Docker component explained with use cases and examples**, essential commands, and troubleshooting. No prior experience needed.

**🐳 Docker Series notes:** [Part 1–5: Image vs Container, Dockerfile, Volumes, Networking, Compose (Fri)](SERIES.md) · **Free tools:** [Dockerfile Generator + more](https://deploy-and-grow.github.io/devops-daily-challenge/tools/) · **Daily practice:** [DevOps Daily Challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · **All answers:** [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) · **Reels:** [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/) (daily 1 PM problem, 7:30 PM DevOps IST)

---

## Table of Contents

1. [What is Docker?](#1-what-is-docker)
2. [Why use Docker?](#2-why-use-docker)
3. [VM vs Container](#3-vm-vs-container)
4. [Install Docker on Windows](#4-install-docker-on-windows)
5. [Install Docker on macOS](#5-install-docker-on-macos)
6. [Install Docker on Linux (Ubuntu/Debian)](#6-install-docker-on-linux-ubuntudebian)
7. [Your First Container](#7-your-first-container)
8. [Images vs Containers](#8-images-vs-containers)
9. [Dockerfile Explained Line by Line](#9-dockerfile-explained-line-by-line)
10. [Volumes — Keep Your Data](#10-volumes--keep-your-data)
11. [Networks — Containers Talking](#11-networks--containers-talking)
12. [Docker Compose](#12-docker-compose)
13. [Every Docker Component — Explanation, Use Case & Example](#13-every-docker-component--explanation-use-case--example)
14. [20 Essential Commands](#14-20-essential-commands)
15. [Troubleshooting](#15-troubleshooting)
16. [Best Practices](#16-best-practices)

---

## 1. What is Docker?

Docker packages your application **with everything it needs** — code, runtime, libraries, settings — into one box called a **container**. That box runs the same way on your laptop, your friend's laptop, and a cloud server.

Think of it like a shipping container: whatever is inside, every ship, truck, and crane handles it the same way. Docker does that for software.

Three words you must know:

| Word | Meaning |
|---|---|
| **Image** | The recipe/blueprint (read-only template) |
| **Container** | A running instance of an image (the actual box) |
| **Dockerfile** | The text file with instructions to build an image |

## 2. Why use Docker?

- **"It works on my machine" — solved.** Same environment everywhere.
- **Fast setup.** New teammate runs one command, full project works.
- **Isolation.** Each app has its own dependencies; no version conflicts.
- **Lightweight.** Containers start in seconds, use far less RAM than VMs.
- **Industry standard.** Almost every DevOps job expects Docker.

## 3. VM vs Container

| | Virtual Machine | Docker Container |
|---|---|---|
| Includes | Full guest operating system | Only app + dependencies |
| Size | GBs | MBs |
| Start time | Minutes | Seconds |
| Isolation | Very strong (hardware level) | Strong (process level) |
| Runs on | Hypervisor | Host OS kernel (shared) |

A VM virtualizes **hardware**. A container virtualizes the **operating system**. That's why containers are so much lighter.

---

## 4. Install Docker on Windows

Docker on Windows runs through **Docker Desktop** with the **WSL 2** backend.

### Requirements

- Windows 10 (version 2004 / build 19041 or newer) or Windows 11, 64-bit
- Virtualization enabled in BIOS/UEFI
- At least 4 GB RAM (8 GB recommended)
- WSL 2 enabled (steps below)

### Steps

1. **Enable WSL 2.** Open PowerShell as Administrator and run:

   ```powershell
   wsl --install
   ```

   Restart your PC when asked. This installs WSL 2 and Ubuntu by default.

2. **Download Docker Desktop** from the official site:
   👉 https://www.docker.com/products/docker-desktop/

3. Run the installer (`Docker Desktop Installer.exe`). Keep **"Use WSL 2 instead of Hyper-V"** checked. Finish and restart if asked.

4. Open **Docker Desktop** from the Start menu. Wait until the whale icon in the system tray is steady (not animating) — Docker is running.

5. **Verify** in PowerShell or Command Prompt:

   ```powershell
   docker --version
   docker run hello-world
   ```

   If you see *"Hello from Docker!"* — setup is complete. 🎉

> **Tip:** In Docker Desktop → Settings → General, keep "Use the WSL 2 based engine" enabled for best performance.

## 5. Install Docker on macOS

### Requirements

- macOS 12 (Monterey) or newer
- Apple Silicon (M1/M2/M3/M4) **or** Intel chip — download the correct version
- At least 4 GB RAM (8 GB recommended)

### Steps

1. Check your chip: Apple menu → **About This Mac**. If it says Apple M1/M2/M3/M4 → Apple Silicon. If it says Intel → Intel.

2. **Download Docker Desktop** for your chip:
   👉 https://www.docker.com/products/docker-desktop/

3. Open the downloaded `.dmg` file and drag **Docker** into the **Applications** folder.

4. Open Docker from Applications. Approve the permission prompts. Wait for the whale icon in the menu bar to become steady.

5. **Verify** in Terminal:

   ```bash
   docker --version
   docker run hello-world
   ```

   *"Hello from Docker!"* means you're ready. 🎉

## 6. Install Docker on Linux (Ubuntu/Debian)

On Linux, Docker runs natively — no Desktop app needed (Docker Desktop for Linux also exists, but the engine below is the standard server setup).

### Steps

1. Update packages and install prerequisites:

   ```bash
   sudo apt update
   sudo apt install -y ca-certificates curl gnupg
   ```

2. Add Docker's official GPG key and repository:

   ```bash
   sudo install -m 0755 -d /etc/apt/keyrings
   curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
   sudo chmod a+r /etc/apt/keyrings/docker.gpg

   echo \
     "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
     $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
     sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
   ```

   > On Debian, replace `ubuntu` with `debian` in the two URLs above.

3. Install Docker Engine + Compose plugin:

   ```bash
   sudo apt update
   sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
   ```

4. **Run Docker without `sudo`** (add your user to the `docker` group):

   ```bash
   sudo usermod -aG docker $USER
   ```

   Log out and log back in (or restart) for this to take effect.

5. **Verify:**

   ```bash
   docker --version
   docker run hello-world
   ```

   *"Hello from Docker!"* — done. 🎉

---

## 7. Your First Container

```bash
docker run hello-world
```

What just happened?

1. Docker looked for the `hello-world` image on your machine — not found.
2. It **pulled** (downloaded) the image from Docker Hub.
3. It created a **container** from that image and ran it.
4. The container printed a message and exited.

Try a real one — run an Nginx web server:

```bash
docker run -d -p 8080:80 --name myweb nginx
```

- `-d` = run in background (detached)
- `-p 8080:80` = your port 8080 → container port 80
- `--name myweb` = friendly name

Open http://localhost:8080 — you should see the Nginx welcome page.

Stop and remove it:

```bash
docker stop myweb
docker rm myweb
```

## 8. Images vs Containers

- **Image** = recipe. Read-only, layered, shareable. Example: `nginx`, `python:3.12`.
- **Container** = cooked dish. A running (or stopped) instance of an image. You can run many containers from one image.

```bash
docker images          # list images on your machine
docker pull python:3.12  # download an image
docker ps              # running containers
docker ps -a           # all containers (including stopped)
```

## 9. Dockerfile Explained Line by Line

A `Dockerfile` is how you package **your own app**. Example for a Python app (full working example in [`examples/`](examples/)):

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "app.py"]
```

| Line | What it does |
|---|---|
| `FROM python:3.12-slim` | Start from the official slim Python image (small size) |
| `WORKDIR /app` | Set working directory inside the container |
| `COPY requirements.txt .` | Copy only the dependency list first (layer caching!) |
| `RUN pip install ...` | Install dependencies at build time |
| `COPY . .` | Copy your application code |
| `EXPOSE 8000` | Document which port the app uses |
| `CMD ["python", "app.py"]` | Command that runs when the container starts |

Build and run it:

```bash
docker build -t myapp .
docker run -d -p 8000:8000 --name myapp myapp
```

- `-t myapp` = tag (name) the image
- `.` = build context (current folder)

> 💡 Don't want to write a Dockerfile by hand? Use our free [Dockerfile Generator](https://deploy-and-grow.github.io/devops-daily-challenge/tools/).

## 10. Volumes — Keep Your Data

Containers are **temporary**. Delete a container and its data is gone — unless you use a **volume**.

```bash
docker volume create mydata
docker run -d -v mydata:/app/data --name myapp myapp
```

Or mount a folder from your computer (bind mount) — great for development:

```bash
docker run -d -v $(pwd)/data:/app/data --name myapp myapp
```

| Type | Use when |
|---|---|
| Named volume (`mydata:/app/data`) | Databases, production data |
| Bind mount (`./data:/app/data`) | Local development, live code changes |

## 11. Networks — Containers Talking

Containers on the same Docker network can talk to each other **by name**:

```bash
docker network create mynet
docker run -d --name db --network mynet postgres
docker run -d --name api --network mynet myapp
```

Inside `api`, the database is reachable at hostname `db` — no IP addresses needed. This is exactly how Docker Compose works under the hood.

## 12. Docker Compose

Real apps have multiple parts: web + database + cache. **Docker Compose** runs them all from one YAML file.

```yaml
services:
  web:
    build: .
    ports:
      - "8000:8000"
    depends_on:
      - db
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: example
    volumes:
      - dbdata:/var/lib/postgresql/data

volumes:
  dbdata:
```

```bash
docker compose up -d     # start everything
docker compose ps        # see status
docker compose logs -f   # follow logs
docker compose down      # stop and remove
```

Full working example: [`examples/docker-compose.yml`](examples/docker-compose.yml)

> ⚠️ Never put real passwords in a Compose file you share publicly. Use environment variables / `.env` files (and add `.env` to `.gitignore`).

## 13. Every Docker Component — Explanation, Use Case & Example

This is the complete map. Every component below follows the same pattern: **What it is → Why use it → Real use case → Example.** Learn these 20 and you understand 95% of Docker used in real jobs.

| # | Component | One-line meaning |
|---|---|---|
| 1 | Image | Read-only blueprint of your app |
| 2 | Container | A running copy of an image |
| 3 | Dockerfile | Recipe file that builds an image |
| 4 | Layer & cache | Each build step saved for fast rebuilds |
| 5 | Registry / Docker Hub | App store for images |
| 6 | Volume | Permanent storage managed by Docker |
| 7 | Bind mount | Your computer folder shared into a container |
| 8 | Network | Private road for containers to talk |
| 9 | Port mapping | Door from your computer into a container |
| 10 | Environment variables | Settings passed in at runtime |
| 11 | Docker Compose | Run many containers from one file |
| 12 | Multi-stage build | Build big, ship small |
| 13 | Healthcheck | Docker asks "are you okay?" regularly |
| 14 | Restart policy | Auto-restart when a container crashes |
| 15 | Resource limits | CPU/memory caps per container |
| 16 | Logs | Everything your app prints |
| 17 | Exec / shell | Go inside a running container |
| 18 | Build context & .dockerignore | What files Docker can see while building |
| 19 | Tag & versioning | Names/versions for images |
| 20 | Prune / cleanup | Delete unused Docker junk |

### 13.1 Image

- **What it is:** A read-only template containing your app, its runtime, libraries, and start command. Like a class in programming, or a recipe.
- **Why use it:** One image runs identically on every machine. You build once, run anywhere, and share it like a file.
- **Real use case:** Your team builds `myapp:1.0` once in CI. The same image runs on staging and production — no "works on my machine" surprises.
- **Example:**

```bash
docker pull nginx:1.27        # download an image
docker images                 # list images (name, tag, size)
docker image inspect nginx    # full details of an image
docker rmi nginx:1.27         # delete an image
```

### 13.2 Container

- **What it is:** A live, running instance of an image, with its own filesystem, network, and process space. Like an object created from a class.
- **Why use it:** Containers start in seconds, are isolated from each other, and can be deleted and recreated cleanly.
- **Real use case:** Run 3 copies of your API container behind a load balancer to handle more traffic; delete one and start a fresh one when it misbehaves.
- **Example:**

```bash
docker run -d --name api myapp:1.0   # create + start
docker ps                            # running containers
docker stop api                      # graceful stop
docker start api                     # start again
docker rm -f api                     # force remove
```

> A stopped container still exists (with its data) until you `docker rm` it. `docker ps -a` shows stopped ones too.

### 13.3 Dockerfile

- **What it is:** A plain-text recipe with instructions (`FROM`, `COPY`, `RUN`, `CMD`...) that Docker follows to build your image.
- **Why use it:** Your environment becomes code — versioned in Git, reviewed in pull requests, rebuilt automatically.
- **Real use case:** A Node.js API: start from Node, install packages, copy code, run the server. Anyone with the repo can build the exact same image.
- **Example:**

```dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY . .
EXPOSE 3000
CMD ["node", "server.js"]
```

```bash
docker build -t myapi:1.0 .
docker run -d -p 3000:3000 myapi:1.0
```

Key instructions: `FROM` base image · `WORKDIR` folder · `COPY` files in · `RUN` build-time command · `ENV` default settings · `EXPOSE` document port · `USER` run as non-root · `CMD` start command · `ENTRYPOINT` fixed start program.

### 13.4 Layer & Build Cache

- **What it is:** Every Dockerfile instruction creates a **layer**. Docker caches layers and reuses them if nothing changed.
- **Why use it:** Rebuilds become seconds instead of minutes — but only if you order instructions smartly: things that change rarely first, code (changes often) last.
- **Real use case:** You change one line of app code. Because `package.json` did not change, Docker reuses the cached `npm ci` layer and skips reinstalling 500 packages.
- **Example:**

```dockerfile
# ✅ Good order: dependencies first, code last
COPY package*.json ./
RUN npm ci
COPY . .

# ❌ Bad order: any code change reinstalls everything
COPY . .
RUN npm ci
```

```bash
docker history myapi:1.0              # see layers and their sizes
docker build --no-cache -t myapi .    # force full rebuild
```

### 13.5 Registry & Docker Hub

- **What it is:** A registry is a storage server for images. **Docker Hub** (hub.docker.com) is the default public registry. Private options: GitHub Container Registry (ghcr.io), AWS ECR, Google Artifact Registry.
- **Why use it:** Share images with your team/servers. Build on your laptop or CI, pull on the production server.
- **Real use case:** CI builds `deployandgrow/myapi:1.0`, pushes to Docker Hub; the cloud server pulls and runs it. Rollback = pull the previous tag.
- **Example:**

```bash
docker login                              # log in to Docker Hub
docker tag myapi:1.0 deployandgrow/myapi:1.0
docker push deployandgrow/myapi:1.0       # upload
docker pull deployandgrow/myapi:1.0       # download anywhere
```

> ⚠️ Never push images containing secrets/passwords to a public registry. Anyone can download and inspect them.

### 13.6 Volume

- **What it is:** Permanent storage managed by Docker, living outside the container. Deleting the container does **not** delete the volume.
- **Why use it:** Databases and uploads must survive container restarts, updates, and deletions.
- **Real use case:** Postgres container is upgraded from version 15 to 16 — you delete the old container, start the new one with the same volume, and all data is still there.
- **Example:**

```bash
docker volume create pgdata
docker run -d --name db -e POSTGRES_PASSWORD=example \
  -v pgdata:/var/lib/postgresql/data postgres:16
docker volume ls
docker volume inspect pgdata
```

### 13.7 Bind Mount

- **What it is:** A folder from **your computer** mounted directly into the container. Files are the same on both sides, live.
- **Why use it:** Local development — edit code on your laptop, the container sees it instantly, no rebuild needed.
- **Real use case:** Developing a Python app: mount your project folder into the container with hot-reload, while dependencies stay inside the container.
- **Example:**

```bash
# Linux/macOS
docker run -d -v $(pwd):/app -p 8000:8000 myapp
# Windows PowerShell
docker run -d -v ${PWD}:/app -p 8000:8000 myapp
# Read-only mount (container cannot change your files)
docker run -d -v $(pwd)/config:/app/config:ro myapp
```

| | Volume | Bind mount |
|---|---|---|
| Managed by | Docker | You (your folder) |
| Best for | Database/production data | Local development |
| Portable | Yes, across machines via backup | Path depends on your computer |

### 13.8 Network (bridge / host / none)

- **What it is:** A virtual network connecting containers. Containers on the same user-defined network reach each other **by container name** (built-in DNS).
- **Why use it:** Your API needs the database, but the database should not be exposed to the internet. A private network gives access only to your containers.
- **Real use case:** `api` container connects to `db:5432` by name; from outside, only the API port is published. The database stays invisible to attackers.
- **Example:**

```bash
docker network create appnet
docker run -d --name db --network appnet postgres:16
docker run -d --name api --network appnet -p 3000:3000 myapi
# Inside api, database host = "db"
docker network ls
docker network inspect appnet
```

| Driver | Meaning | Use when |
|---|---|---|
| `bridge` (default) | Private network, publish ports manually | Almost always ✅ |
| `host` | Container shares host network directly | Special performance/monitoring cases (Linux) |
| `none` | No network at all | Batch jobs that must be fully isolated |

### 13.9 Port Mapping

- **What it is:** `-p HOST_PORT:CONTAINER_PORT` opens a door from your computer into the container. Without it, a container's web server is unreachable from your browser.
- **Why use it:** Run many services on one machine without port conflicts; expose only what must be public.
- **Real use case:** Two versions of your app for testing: v1 on port 3001, v2 on port 3002, both using container port 3000 internally.
- **Example:**

```bash
docker run -d -p 8080:80 nginx        # browser: localhost:8080
docker run -d -p 3001:3000 myapi:1.0
docker run -d -p 3002:3000 myapi:2.0
docker port <container>               # see mappings
```

> "Port already in use" error = something on your computer already uses the host port. Change the left number: `-p 8081:80`.

### 13.10 Environment Variables

- **What it is:** Key=value settings passed to the container at runtime (`-e KEY=value`), read by your app from the environment.
- **Why use it:** Same image, different settings per environment (dev/staging/production) — and secrets stay out of the image and Git.
- **Real use case:** One API image everywhere; `DATABASE_URL` and `API_KEY` differ per server, injected at deploy time.
- **Example:**

```bash
docker run -d -e PORT=3000 -e DATABASE_URL=postgres://db:5432/app myapi
docker run -d --env-file .env myapi     # many variables from a file
```

```text
# .env  (add this file to .gitignore — never commit secrets!)
PORT=3000
DATABASE_URL=postgres://db:5432/app
API_KEY=your-secret-here
```

In Python: `os.environ["DATABASE_URL"]` · In Node: `process.env.DATABASE_URL`.

### 13.11 Docker Compose

- **What it is:** One YAML file (`docker-compose.yml`) describing all your containers (services), networks, and volumes. One command starts everything.
- **Why use it:** Real apps are never one container. Compose replaces 10 long `docker run` commands with a readable, shareable file.
- **Real use case:** Web + Postgres + Redis for local development: a new teammate clones the repo, runs `docker compose up`, and the full stack works.
- **Example:**

```yaml
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgres://db:5432/app
    depends_on:
      - db
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: example
    volumes:
      - dbdata:/var/lib/postgresql/data
volumes:
  dbdata:
```

```bash
docker compose up -d        # start all
docker compose ps           # status
docker compose logs -f web  # follow one service's logs
docker compose down         # stop + remove (volumes stay)
docker compose down -v      # stop + DELETE volumes (data gone!)
```

### 13.12 Multi-Stage Build

- **What it is:** One Dockerfile with multiple `FROM` stages. Stage 1 builds (compilers, dev tools), final stage copies only the result into a tiny runtime image.
- **Why use it:** Smaller images = faster pulls, less disk, smaller attack surface. A Go/Java/Node build image can shrink from 1 GB to 50 MB.
- **Real use case:** Build a React/Node app with all dev dependencies, then serve only the built files from a small Nginx image.
- **Example:**

```dockerfile
# Stage 1: build
FROM node:20 AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# Stage 2: tiny runtime
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
```

### 13.13 Healthcheck

- **What it is:** A command Docker runs inside the container every few seconds to verify the app actually works — not just that the process exists.
- **Why use it:** A container can be "running" while the app inside is deadlocked. Healthchecks let Compose/orchestrators detect and replace sick containers.
- **Real use case:** Your API process is up but the database connection died. Healthcheck fails → status shows `(unhealthy)` → monitoring alerts you / restarts it.
- **Example:**

```dockerfile
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD curl -f http://localhost:3000/health || exit 1
```

```bash
docker ps    # STATUS shows (healthy) or (unhealthy)
```

In Compose you can also wait for a healthy database before starting the web service (`depends_on: condition: service_healthy`).

### 13.14 Restart Policy

- **What it is:** Tells Docker what to do when a container exits or the machine reboots: `no` (default), `on-failure`, `unless-stopped`, `always`.
- **Why use it:** Production services must come back automatically after a crash or server reboot — at 3 AM, without you.
- **Real use case:** Your API on a cloud VM: server reboots for updates, Docker restarts the container automatically, site is back before you wake up.
- **Example:**

```bash
docker run -d --restart unless-stopped --name api myapi
docker run -d --restart on-failure:5 myapi   # retry max 5 times
```

In Compose: `restart: unless-stopped`. Use `unless-stopped` for most production services.

### 13.15 Resource Limits (CPU / Memory)

- **What it is:** Caps on how much CPU and RAM a container may use (`--cpus`, `--memory`).
- **Why use it:** One buggy container (memory leak, infinite loop) must not kill the whole server and every other app on it.
- **Real use case:** A thumbnail-processing worker occasionally eats all RAM. Capped at 512 MB, it gets killed and restarted alone; the main website never notices.
- **Example:**

```bash
docker run -d --cpus="1.5" --memory="512m" --name worker myworker
docker stats    # live CPU/memory usage of all containers
```

In Compose (modern syntax): `cpus: 1.5` and `mem_limit: 512m` under the service.

### 13.16 Logs

- **What it is:** Everything your app prints to stdout/stderr, captured by Docker. This is your first debugging tool.
- **Why use it:** When a container crashes or misbehaves, the real error is almost always in the logs.
- **Real use case:** Container exits immediately after start → `docker logs` shows `ModuleNotFoundError` → you fix the Dockerfile and rebuild.
- **Example:**

```bash
docker logs api              # all logs
docker logs -f api           # follow live (Ctrl+C to exit)
docker logs --tail 100 api   # last 100 lines
docker logs --since 10m api  # last 10 minutes
```

> Rule: apps in containers should log to stdout, not to files inside the container.

### 13.17 Exec / Shell Inside a Container

- **What it is:** `docker exec` runs a new command inside an already-running container — including an interactive shell.
- **Why use it:** Debugging: check files, environment variables, network connectivity from the container's point of view.
- **Real use case:** API cannot reach the database. You exec into the API container and `ping db` / `curl` to test — proving whether it is a network or app problem.
- **Example:**

```bash
docker exec -it api bash        # interactive shell (Debian/Ubuntu images)
docker exec -it api sh          # alpine images have sh, not bash
docker exec api env             # print environment variables
docker exec -it db psql -U postgres   # database shell
```

Type `exit` to leave. Changes made inside a container are lost when it is removed — fix the Dockerfile, not the container.

### 13.18 Build Context & .dockerignore

- **What it is:** The **build context** is the folder you send to Docker with `docker build .` — everything in it is available to `COPY`. `.dockerignore` lists files to exclude, like `.gitignore` for Docker.
- **Why use it:** Faster builds, smaller images, and no accidental secrets (`.env`, `.git`) baked into your image.
- **Real use case:** Without `.dockerignore`, your 800 MB `node_modules` and `.git` folder get copied into every image. With it, builds take seconds.
- **Example:**

```text
# .dockerignore
node_modules
.git
.env
*.log
dist
__pycache__
```

```bash
docker build -t myapi .    # "." = build context = current folder
```

### 13.19 Tag & Versioning

- **What it is:** A tag is a version label after the image name: `myapi:1.0`, `postgres:16`, `python:3.12-slim`. No tag = `latest`.
- **Why use it:** Predictable deploys and instant rollback. `latest` can change under you and break production without any code change.
- **Real use case:** Deploy `myapi:1.4`; a bug appears; rollback in one command by running `myapi:1.3` again. Old image still exists.
- **Example:**

```bash
docker build -t myapi:1.4 .
docker tag myapi:1.4 myapi:latest
docker run -d myapi:1.3        # rollback
```

Good tagging habits: app version (`1.4.0`), git commit (`myapi:a1b2c3d`), or date. Pin base images too: `python:3.12-slim`, not `python:latest`.

### 13.20 Prune / Cleanup

- **What it is:** Commands that delete unused containers, images, networks, volumes, and build cache.
- **Why use it:** Docker quietly eats disk space — old images and cache can grow to tens of GB and crash builds with "no space left on device".
- **Real use case:** CI server disk full at midnight. `docker system prune` frees 20 GB of old images; builds work again.
- **Example:**

```bash
docker system df              # how much space Docker uses
docker container prune        # remove stopped containers
docker image prune            # remove dangling images
docker volume prune           # remove unused volumes (careful: data!)
docker system prune           # containers + networks + dangling images + cache
docker system prune -a        # also unused images (re-download later)
```

> ⚠️ `prune` asks for confirmation. Read it — especially volumes, which may contain real data.

---

## 14. 20 Essential Commands

| # | Command | What it does |
|---|---|---|
| 1 | `docker --version` | Check Docker version |
| 2 | `docker pull <image>` | Download an image |
| 3 | `docker images` | List images |
| 4 | `docker run <image>` | Create + start a container |
| 5 | `docker run -d -p 8080:80 <image>` | Run in background with port mapping |
| 6 | `docker ps` | Running containers |
| 7 | `docker ps -a` | All containers |
| 8 | `docker stop <name>` | Stop a container |
| 9 | `docker start <name>` | Start a stopped container |
| 10 | `docker restart <name>` | Restart a container |
| 11 | `docker rm <name>` | Remove a container |
| 12 | `docker rmi <image>` | Remove an image |
| 13 | `docker logs <name>` | See container logs |
| 14 | `docker logs -f <name>` | Follow logs live |
| 15 | `docker exec -it <name> bash` | Open a shell inside a container |
| 16 | `docker build -t <name> .` | Build image from Dockerfile |
| 17 | `docker compose up -d` | Start Compose services |
| 18 | `docker compose down` | Stop Compose services |
| 19 | `docker volume ls` | List volumes |
| 20 | `docker system prune` | Clean unused images/containers/networks |

Full cheat sheet: [COMMANDS.md](COMMANDS.md)

## 15. Troubleshooting

Quick fixes for the most common errors. Full guide: [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

**Port already in use**
```
bind: address already in use
```
Something else uses that port. Find it or pick another port: `-p 8081:80` instead of `-p 8080:80`.

**Permission denied (Linux)**
```
permission denied while trying to connect to the Docker daemon socket
```
Add yourself to the docker group: `sudo usermod -aG docker $USER`, then log out and back in.

**Container exits immediately**
Check why: `docker ps -a` (see exit code), then `docker logs <name>` — the real error is in the logs.

**No space left on device**
Clean up: `docker system prune -a` (removes unused images too — careful, you'll re-download them later).

## 16. Best Practices

1. **Use slim/alpine base images** — smaller = faster, safer.
2. **Copy dependency files first**, install, then copy code — layer caching makes rebuilds fast.
3. **Add a `.dockerignore`** — keep `node_modules`, `.git`, etc. out of the image.
4. **Don't run as root** — add a non-root `USER` in your Dockerfile.
5. **Pin versions** — `python:3.12-slim`, not `python:latest`, so builds stay predictable.
6. **One process per container** — web in one, database in another, connect with Compose.
7. **Never bake secrets into images** — pass them as environment variables at runtime.

---

## Keep Learning

- 📸 Instagram: [@deploy.and.grow](https://www.instagram.com/deploy.and.grow) — daily DevOps reels + problem of the day
- 🛠️ Free tools: [Dockerfile Generator, Cron Maker, chmod Calculator, YAML Validator](https://deploy-and-grow.github.io/devops-daily-challenge/tools/)
- 🎯 Practice daily: [DevOps Daily Challenge](https://deploy-and-grow.github.io/devops-daily-challenge/)
- 📚 Official docs: https://docs.docker.com/

**Build • Deploy • Grow** 🚀
