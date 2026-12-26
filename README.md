# 🐳 Complete Docker Guide for Beginners

> **Build • Deploy • Grow** — by [DeployAndGrow](https://www.instagram.com/deploy.and.grow)

Everything you need to start with Docker: what it is, how to **download and set it up on Windows, macOS, and Linux**, your first container, Dockerfile, volumes, networks, Docker Compose, essential commands, and troubleshooting. No prior experience needed.

**Free tools:** [Dockerfile Generator + more](https://deploy-and-grow.github.io/devops-daily-challenge/tools/) · **Daily practice:** [DevOps Daily Challenge](https://deploy-and-grow.github.io/devops-daily-challenge/)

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
13. [20 Essential Commands](#13-20-essential-commands)
14. [Troubleshooting](#14-troubleshooting)
15. [Best Practices](#15-best-practices)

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

## 13. 20 Essential Commands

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

## 14. Troubleshooting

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

## 15. Best Practices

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
