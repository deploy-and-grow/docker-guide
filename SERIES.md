# 🐳 Docker Series — Notes

> **Build • Deploy • Grow** — by [DeployAndGrow](https://www.instagram.com/deploy.and.grow/)
> One topic, finished properly. Reels daily **7:30 PM IST**, problem reel **1:00 PM IST** on [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/).
> Full guide: [docker-guide README](README.md) · Daily practice: [DevOps Daily Challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · All answers: [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) · Free tools: [Dockerfile Generator + more](https://deploy-and-grow.github.io/devops-daily-challenge/tools/)

| Part | Topic | Reel |
|------|-------|------|
| 1 | Image vs Container | Monday 7:30 PM IST — **live** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · [answer](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) |
| 2 | Dockerfile line by line | Tuesday 7:30 PM IST — **live** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · [answer](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) |
| 3 | Volumes | Wednesday 7:30 PM IST — **live** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · [answer](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) |
| 4 | Networking | Thursday 7:30 PM IST — **live** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · [answer](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) |
| 5 | Docker Compose | Friday 7:30 PM IST — **live** · [reel](https://www.instagram.com/reel/Dhp9bZgvDlx/) · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) |
| 6 | Image size | Saturday 8:30 PM IST — **today** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) |
| 7 | Healthcheck | Sunday 8:30 PM IST — **coming** |

---

## Part 1 — Image vs Container

**The one-line difference:** an **image** is the recipe; a **container** is the dish cooking from it.

| | Image | Container |
|---|---|---|
| What it is | Read-only template (app + dependencies + config) | A running instance of an image |
| State | Frozen, shareable, versioned with tags | Alive: has its own writable layer, process, network |
| Analogy | Recipe card / class in code | The meal / object created from the class |
| Commands | `docker images`, `docker pull`, `docker build` | `docker ps`, `docker run`, `docker stop`, `docker logs` |

Key points from the reel:

- One image → **many containers** can run from it at the same time.
- `docker run` = create + start a container from an image.
- `docker ps` shows running containers; `docker ps -a` shows stopped ones too.
- Container stops ≠ image deleted. The image stays; you can run it again.

### 🎯 Part 1 Challenge

> **Container stops. Does your data inside it survive?**

Answer: without a **volume**, data inside the container is lost when it is removed; with a volume, data survives. Full answer on the [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/).

---

## Part 2 — Dockerfile Line by Line

A `Dockerfile` is the recipe that **builds** an image. Every line is one instruction, and Docker caches each line as a **layer**.

```dockerfile
FROM node:20-alpine        # 1. Base image — start from a ready-made OS + runtime
WORKDIR /app               # 2. Working folder inside the container
COPY package*.json ./      # 3. Copy dependency list FIRST (cache trick, see below)
RUN npm install            # 4. Install dependencies — cached if package.json unchanged
COPY . .                   # 5. Copy your app code
EXPOSE 3000                # 6. Document the port the app listens on
CMD ["node", "server.js"]  # 7. Default command when the container starts
```

| Instruction | Meaning | Common mistake |
|---|---|---|
| `FROM` | Base image to start from | Using `latest` tag — builds break silently later |
| `WORKDIR` | Folder for everything after it | Using `RUN cd /app` — doesn't persist between lines |
| `COPY` | Copy files from your machine into the image | Copying everything before installing deps — cache wasted |
| `RUN` | Run a command **while building** the image | Trying to start the server here — that's `CMD`'s job |
| `EXPOSE` | Documents the port (doesn't publish it) | Thinking it opens the port — you still need `-p 3000:3000` |
| `CMD` | Default command **when container starts** | Writing it as a shell string — prefer the `["..."]` form |

**The cache trick (most important):** copy `package.json` and install dependencies *before* copying your code. Code changes daily, dependencies rarely — so rebuilds skip the slow install step.

**Build & run:**

```bash
docker build -t myapp .          # build image named myapp from this folder
docker run -p 3000:3000 myapp    # run it, map port 3000
```

Generate a ready Dockerfile for Node / Python / Java / Go with the free [Dockerfile Generator](https://deploy-and-grow.github.io/devops-daily-challenge/tools/).

### 🎯 Part 2 Challenge

> **`COPY . .` before `pip install` — good or bad? Why?**

Answer: **BAD** — it breaks the build cache: any small code change invalidates that layer, so `pip install` reruns fully on every build. Fix: copy `requirements.txt` first, `RUN pip install`, then `COPY . .`. Full answer on the [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/).

---

## Part 3 — Volumes

**Container delete = data delete?** A container's own writable layer is **temporary** — delete the container and everything written inside it is gone. A **volume** lives **outside** the container, managed by Docker, so the data survives container deletion and recreation.

```bash
docker volume create mydata          # create a named volume
docker run -v mydata:/data myapp     # mount it at /data inside the container
docker volume ls                     # list volumes
docker volume inspect mydata         # where Docker stores it
```

| | Bind mount | Volume |
|---|---|---|
| What it is | A folder from your own computer | Storage Docker manages for you |
| Example | `-v /home/user/app:/app` | `-v mydata:/data` |
| Best for | Local development, live code edits | Databases and app data that must persist |

Key points from the reel:

- Container layer = temporary. Volume = outside the container, data stays safe.
- Deleting the container does **not** delete its named volumes.
- Careful with volume-removing commands — Part 5 challenge covers one of them.

### 🎯 Part 3 Challenge

> **Volume bhi delete kar diya, to data wapas aayega?** (`docker volume rm mydata`)

Answer: **NO** — unless you have a backup. `docker volume rm mydata` permanently removes the volume and its data; Docker does not keep a recycle bin for it. Deleting the container alone keeps the volume safe, but deleting the volume itself deletes the data. Backup first if it matters. Full answer on the [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/).

---

## Part 4 — Networking

**Container A can't reach B. Why?** Usually because the app is calling `localhost` — and inside a container, `localhost` means **that container itself**, not the other one.

```bash
docker network create mynet                       # one custom network
docker run -d --name db --network mynet postgres  # database container named db
docker run -d --name app --network mynet -p 8080:80 myapp
# inside app: ping db   /   host = db
```

Key points from the reel:

- Put both containers on the **same custom (user-defined) network**.
- Call the other container **by name** — Docker's built-in DNS turns the name into its IP (`ping db`, `host = db`).
- The default bridge network does not give you this name resolution — use a custom network.
- Access from outside the host still needs a published port: `-p 8080:80`.
- **Yaad rakho: andar naam, bahar port** — inside: name, outside: port.

### 🎯 Part 4 Challenge

> **App container me `host = localhost:5432` par database connect nahi ho raha, host me kya likhoge?**

Answer on the [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/).

---

## Part 5 — Docker Compose (live)

**One file, whole app.** Instead of long `docker run` commands for every container, Compose describes all your services — app, database, cache — in one `docker-compose.yml`, and starts them together on one network where they reach each other by service name (Part 4, automated).

```yaml
services:
  app:
    build: .
    ports:
      - "8080:80"
    environment:
      - DB_HOST=db        # service name = hostname, like Part 4
    depends_on:
      - db
  db:
    image: postgres
    volumes:
      - mydata:/var/lib/postgresql/data   # Part 3 volumes, declared
volumes:
  mydata:
```

```bash
docker compose up -d     # start everything
docker compose ps        # see services
docker compose logs -f   # follow logs
docker compose down      # stop everything
```

Part 5 reel: **live** — [watch it on Instagram](https://www.instagram.com/reel/Dhp9bZgvDlx/). Part 6 (image size) today Saturday 8:30 PM IST — follow [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/) so it doesn't miss you.

### 🎯 Part 5 Challenge

> **`docker compose down -v` — data safe ya gone?**

Answer in today's (Saturday) 12 PM Story, then on the [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/).

---

---

## Part 6 — Image Size (today)

**Image 1.2GB ki hai — 80MB kaise hogi?** Teen moves yaad rakho:

1. **Slim / alpine base** — poora bada OS mat ghusao; chhota base image lo.
2. **Multi-stage build** — build tools pehle stage me rahenge, final image me sirf app/runtime jayegi.
3. **`.dockerignore` + fewer layers** — faltu files aur cache image ke andar nahi jayenge.

```dockerfile
# Stage 1: build
FROM node:20 AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Stage 2: final image — only the built app
FROM node:20-alpine
WORKDIR /app
COPY --from=build /app/dist ./dist
CMD ["node", "dist/server.js"]
```

Part 6 reel: **today Saturday 8:30 PM IST** on [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/). Part 7 (Healthcheck) Sunday 8:30 PM IST — follow so it doesn't miss you.

### 🎯 Part 6 Challenge

> **Image huge hai kyunki build tools + cache andar hain — ek fix sabse zyada size kam karega, kaunsa aur kyun?**

Answer Sunday in Story, then on the [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/).

---

⭐ Star this repo · 📸 Follow [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/) so Part 7 (Healthcheck, Sunday) doesn't miss you
