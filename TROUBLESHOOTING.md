# 🔧 Docker Troubleshooting

By [DeployAndGrow](https://www.instagram.com/deploy.and.grow) · Full guide: [README.md](README.md)

## 1. Port already in use

```
Error starting userland proxy: listen tcp4 0.0.0.0:8080: bind: address already in use
```

**Why:** Another app/container already uses that host port.

**Fix:**
- Use a different host port: `docker run -p 8081:80 nginx`
- Or find what's using it:
  - Linux/macOS: `lsof -i :8080`
  - Windows (PowerShell): `netstat -ano | findstr :8080`
- Check old containers: `docker ps` — stop the one holding the port.

## 2. Permission denied (Linux)

```
permission denied while trying to connect to the Docker daemon socket at unix:///var/run/docker.sock
```

**Why:** Your user is not in the `docker` group.

**Fix:**
```bash
sudo usermod -aG docker $USER
```
Then **log out and log back in** (or restart). Verify with `docker run hello-world` (no sudo).

## 3. Container exits immediately

**Why:** The main process inside finished or crashed. Containers live only as long as their main process.

**Fix — always read the logs first:**
```bash
docker ps -a            # check exit code
docker logs <name>      # the real error is here
```
Common causes: app crash on startup, missing environment variable, wrong `CMD` in Dockerfile, port already taken inside.

## 4. Cannot connect to the Docker daemon

```
Cannot connect to the Docker daemon at unix:///var/run/docker.sock. Is the docker daemon running?
```

**Fix:**
- **Windows/macOS:** Open Docker Desktop and wait for the whale icon to be steady.
- **Linux:** `sudo systemctl start docker` and check `sudo systemctl status docker`.

## 5. No space left on device

**Why:** Old images/containers/volumes filled the disk.

**Fix:**
```bash
docker system df          # see what's using space
docker system prune       # safe cleanup
docker system prune -a    # also remove unused images
```
⚠️ `docker system prune -a --volumes` deletes unused volumes too — database data in unused volumes will be lost.

## 6. Image pull fails / manifest unknown

```
manifest for myimage:latest not found: manifest unknown
```

**Why:** Wrong image name or tag (typo), or the image is private.

**Fix:** Check spelling and tag on Docker Hub. For private images, `docker login` first.

## 7. Dockerfile build is slow every time

**Why:** Layer cache is being invalidated — usually because you copy all code before installing dependencies.

**Fix:** Copy dependency file first, install, then copy code:
```dockerfile
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```
Also add a `.dockerignore` (node_modules, .git, __pycache__, .env).

## 8. Changes not showing in the container

**Why:** You're running an old image/container, or the browser cache.

**Fix:**
```bash
docker compose up -d --build   # rebuild + restart
# or
docker build -t myapp . && docker rm -f myapp && docker run -d -p 8000:8000 --name myapp myapp
```

## 9. Windows: WSL 2 errors / Docker Desktop won't start

**Fix checklist:**
1. Virtualization enabled in BIOS/UEFI.
2. `wsl --update` in PowerShell (Admin), then restart.
3. `wsl --set-default-version 2`
4. Docker Desktop → Settings → General → "Use the WSL 2 based engine" is checked.
5. Still stuck: Docker Desktop → Troubleshoot → Restart / Reset to factory defaults (last resort — deletes local images/containers).

## 10. macOS: "Docker Desktop is starting" forever

**Fix:** Quit Docker Desktop fully, reopen it. If it persists: Docker Desktop → Troubleshoot → Clean / Purge data (last resort). Make sure you downloaded the correct chip version (Apple Silicon vs Intel).

---

**Golden rule:** `docker logs <name>` first. The answer is almost always in the logs.

**Build • Deploy • Grow** 🚀 · Daily challenge: https://deploy-and-grow.github.io/devops-daily-challenge/
