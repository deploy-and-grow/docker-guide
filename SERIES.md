# 🐳 Docker Series — Notes

> **Build • Deploy • Grow** — by [DeployAndGrow](https://www.instagram.com/deploy.and.grow/)
> One topic, finished properly. Reels daily **7:30 PM IST**, problem reel **1:00 PM IST** on [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/).
> Full guide: [docker-guide README](README.md) · Daily practice: [DevOps Daily Challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · All answers: [Answers page](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) · Free tools: [Dockerfile Generator + more](https://deploy-and-grow.github.io/devops-daily-challenge/tools/)

| Part | Topic | Reel |
|------|-------|------|
| 1 | Image vs Container | Monday 7:30 PM IST — **live** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · [answer](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) |
| 2 | Dockerfile line by line | Tuesday 7:30 PM IST — **live today** · [challenge](https://deploy-and-grow.github.io/devops-daily-challenge/) · [answer](https://deploy-and-grow.github.io/devops-daily-challenge/answers/) |
| 3 | Volumes | Wednesday 7:30 PM IST |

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

⭐ Star this repo · 📸 Follow [@deploy.and.grow](https://www.instagram.com/deploy.and.grow/) so Part 3 doesn't miss you
