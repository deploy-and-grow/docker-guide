# Example Dockerfile — simple Python web app
# Build:  docker build -t myapp .
# Run:    docker run -d -p 8000:8000 --name myapp myapp

# 1. Start from a small official Python image
FROM python:3.12-slim

# 2. Working directory inside the container
WORKDIR /app

# 3. Copy dependency list first (layer caching: rebuilds stay fast)
COPY requirements.txt .

# 4. Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the application code
COPY app.py .

# 6. Run as a non-root user (security best practice)
RUN useradd --create-home appuser
USER appuser

# 7. Document the port the app listens on
EXPOSE 8000

# 8. Command that runs when the container starts
CMD ["python", "app.py"]
