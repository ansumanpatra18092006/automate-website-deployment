# =============================================================
# Dockerfile
# Builds a container image for the Flask website.
#
# Beginner note: think of this file as a recipe. Docker reads it
# top-to-bottom and builds an "image" (a snapshot) that can be run
# as an identical container anywhere - your laptop, a server, or
# in the Jenkins/GitHub Actions pipeline.
# =============================================================

# 1. Start from an official, lightweight Python base image.
FROM python:3.12-slim

# 2. Set metadata (optional but good practice).
LABEL maintainer="student@example.com"
LABEL description="Automated Website Deployment using CI/CD - Flask app"

# 3. Set the working directory inside the container.
WORKDIR /app

# 4. Copy only the requirements file first.
#    This is a Docker caching trick: dependencies rarely change,
#    so Docker can reuse this layer and skip re-installing packages
#    every time we only change our HTML/CSS/JS code.
COPY app/requirements.txt .

# 5. Install Python dependencies inside the container.
RUN pip install --no-cache-dir -r requirements.txt

# 6. Now copy the rest of the application code.
COPY app/ .

# 7. Tell Docker which port the app listens on (documentation only,
#    doesn't actually publish the port - that happens with -p or
#    docker-compose "ports:").
EXPOSE 5000

# 8. Define environment variables (can be overridden at runtime).
ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

# 9. The command that runs when the container starts.
CMD ["python", "app.py"]
