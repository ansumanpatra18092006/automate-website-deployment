# 🚀 Automated Website Deployment using CI/CD

A beginner-friendly, end-to-end **DevOps project** that takes a simple website
from source code to a running, containerized deployment — automatically —
using **Git, GitHub, Docker, Jenkins, and GitHub Actions**.


---

## 📌 Table of Contents

1. [Project Overview](#-project-overview)
2. [Tech Stack](#-tech-stack)
3. [Project Structure](#-project-structure)
4. [Understanding the DevOps Lifecycle](#-understanding-the-devops-lifecycle)
5. [How Each Tool Fits In](#-how-each-tool-fits-in)
6. [Running the Project Locally (No Docker)](#-running-the-project-locally-no-docker)
7. [Running with Docker & docker-compose](#-running-with-docker--docker-compose)
8. [Setting Up Git & GitHub](#-setting-up-git--github)
9. [CI/CD Pipeline #1: Jenkins](#-cicd-pipeline-1-jenkins)
10. [CI/CD Pipeline #2: GitHub Actions](#-cicd-pipeline-2-github-actions)
11. [API Reference](#-api-reference)
12. [Common Issues & Troubleshooting](#-common-issues--troubleshooting)
13. [Ideas to Extend This Project](#-ideas-to-extend-this-project)

---

## 📖 Project Overview

This project is a small company website ("CloudNova Solutions") with four
pages — **Home, About, Services, Contact** — served by a **Python Flask**
backend that also exposes a small **REST API**. The whole app is packaged
into a **Docker** container, and two separate, fully working CI/CD pipelines
are provided:

- A **Jenkinsfile** — for teams running their own Jenkins server.
- A **GitHub Actions workflow** — for a "no server needed" CI/CD experience
  built directly into GitHub.

Both pipelines perform the same core DevOps steps:

```
Clone Repo → Install Dependencies → Run Tests → Build Docker Image → Deploy Container
```

---

## 🛠 Tech Stack

| Layer            | Technology                          |
|-------------------|--------------------------------------|
| Frontend          | HTML5, CSS3, Vanilla JavaScript      |
| Backend           | Python 3, Flask                      |
| Testing           | Pytest                               |
| Containerization  | Docker, Docker Compose               |
| CI/CD (Option A)  | Jenkins (Declarative Pipeline)       |
| CI/CD (Option B)  | GitHub Actions                       |
| Version Control   | Git & GitHub                         |

---

## 📁 Project Structure

```
devops-cicd-project/
├── app/
│   ├── app.py                  # Flask application (routes + REST API)
│   ├── requirements.txt        # Python dependencies
│   ├── templates/              # Jinja2 HTML templates
│   │   ├── base.html           # Shared layout (navbar/footer)
│   │   ├── index.html          # Home page
│   │   ├── about.html          # About page
│   │   ├── services.html       # Services page
│   │   └── contact.html        # Contact page
│   ├── static/
│   │   ├── css/style.css       # All styling (responsive)
│   │   └── js/script.js        # Fetches API data, handles form
│   └── tests/
│       └── test_app.py         # Pytest test suite
├── Dockerfile                  # Instructions to containerize the app
├── docker-compose.yml          # One-command local deployment
├── Jenkinsfile                 # Jenkins CI/CD pipeline definition
├── .github/
│   └── workflows/
│       └── ci-cd.yml           # GitHub Actions CI/CD pipeline
├── .gitignore
└── README.md                   # You are here
```

---

## 🔄 Understanding the DevOps Lifecycle

DevOps is a culture/practice that merges **Dev**elopment and **Op**erations
to ship software faster and more reliably. The typical lifecycle looks like
this, and this project maps directly onto it:

| DevOps Phase   | What Happens Here                                              | In This Project                              |
|----------------|------------------------------------------------------------------|-----------------------------------------------|
| **Plan**       | Decide features & architecture                                   | Website pages + REST API planned upfront      |
| **Code**       | Write the application                                             | Flask app, HTML/CSS/JS                        |
| **Build**      | Package the app so it can run anywhere                            | `Dockerfile` builds a Docker image            |
| **Test**       | Automatically verify the code works                               | `pytest` test suite (`test_app.py`)           |
| **Release**    | Prepare a versioned, deployable artifact                          | Tagged Docker image (`build-<number>`)        |
| **Deploy**     | Put the app on a server/container so users can access it          | `docker run` step in Jenkins/GitHub Actions   |
| **Operate**    | Keep the app running (restart policies, health checks)            | `restart: unless-stopped`, `/api/health`      |
| **Monitor**    | Observe the app's health and gather feedback                      | `/api/health` endpoint, container logs        |

The cycle then repeats: feedback from monitoring feeds back into planning
the next set of changes. **CI/CD is what automates the Build → Test →
Release → Deploy steps**, so this loop can happen many times a day instead
of once every few months.

---

## 🔗 How Each Tool Fits In

- **Git** — tracks every change to the code as a "commit", so you can see
  history, undo mistakes, and collaborate without overwriting each other's work.
- **GitHub** — hosts the Git repository in the cloud and is the trigger point
  for both CI/CD pipelines (a push to `main` kicks off automation).
- **Docker** — solves "it works on my machine" by packaging the app + all its
  dependencies (Python, Flask, libraries) into one portable **image**. Anyone
  can run that exact image anywhere Docker is installed.
- **Jenkins** — an automation server that watches the GitHub repo and runs a
  defined pipeline (the `Jenkinsfile`) whenever new code arrives: install →
  test → build → deploy.
- **GitHub Actions** — does the same job as Jenkins, but is built directly
  into GitHub itself (no separate server to install/maintain), defined in a
  YAML file inside `.github/workflows/`.

**CI (Continuous Integration)** = automatically testing/building every code
change.
**CD (Continuous Deployment/Delivery)** = automatically shipping that change
to a running environment once it passes CI.

---

## 💻 Running the Project Locally (No Docker)

Useful for quick development/debugging without Docker.

```bash
# 1. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r app/requirements.txt

# 3. Run the automated tests
pytest app/tests/test_app.py -v

# 4. Start the Flask app
cd app
python app.py
```

Now open your browser at **http://localhost:5000**.

---

## 🐳 Running with Docker & docker-compose

This is the recommended way to run the project, since it matches exactly
what the CI/CD pipelines do.

### Option A: Plain Docker

```bash
# Build the image
docker build -t cicd-demo-website .

# Run the container
docker run -d -p 5000:5000 --name cicd-demo-website cicd-demo-website

# Check it's healthy
curl http://localhost:5000/api/health

# Stop and remove when done
docker stop cicd-demo-website && docker rm cicd-demo-website
```

### Option B: docker-compose (recommended, one command)

```bash
docker-compose up --build
```

Visit **http://localhost:5000**. Stop it with `Ctrl+C`, then clean up with:

```bash
docker-compose down
```

---

## 🌱 Setting Up Git & GitHub

```bash
# Initialize git in the project folder
git init

# Stage and commit all files
git add .
git commit -m "Initial commit: CI/CD demo project"

# Create a new repository on GitHub first, then link it:
git remote add origin https://github.com/<your-username>/<your-repo>.git
git branch -M main
git push -u origin main
```

Every future change follows: `git add .` → `git commit -m "message"` →
`git push`. Pushing to `main` is exactly what triggers the **GitHub Actions**
workflow, and (once configured) can also trigger a **Jenkins** build via a
webhook.

---

## 🔧 CI/CD Pipeline #1: Jenkins

The `Jenkinsfile` in the project root defines a **Declarative Pipeline**
with 5 stages:

1. **Clone Repository** — `checkout scm` pulls the latest code.
2. **Install Dependencies** — creates a virtual environment and runs
   `pip install -r app/requirements.txt`.
3. **Run Tests** — executes `pytest app/tests/test_app.py`. If any test
   fails, the pipeline stops here — nothing broken gets deployed.
4. **Build Docker Image** — runs `docker build` to produce a tagged image
   (`cicd-demo-website:build-<BUILD_NUMBER>`).
5. **Deploy Container** — removes any old running container and starts a
   fresh one from the newly built image.

### How to set this up

1. Install Jenkins (locally via Docker, or on a VM):
   ```bash
   docker run -d -p 8080:8080 -p 50000:50000 --name jenkins \
       -v /var/run/docker.sock:/var/run/docker.sock \
       jenkins/jenkins:lts
   ```
2. Open `http://localhost:8080`, complete the setup wizard, and install the
   recommended plugins plus the **Docker Pipeline** plugin.
3. Create a **New Item → Pipeline**.
4. Under "Pipeline", choose **"Pipeline script from SCM"**, set SCM to
   **Git**, and paste your GitHub repository URL.
5. Set the script path to `Jenkinsfile` (the default).
6. (Optional) Add a GitHub webhook so Jenkins builds automatically on every
   push: **GitHub repo → Settings → Webhooks → Add webhook** pointing to
   `http://<your-jenkins-url>/github-webhook/`.
7. Click **Build Now** to trigger it manually the first time.

---

## ⚙️ CI/CD Pipeline #2: GitHub Actions

The `.github/workflows/ci-cd.yml` file mirrors the Jenkins pipeline but
requires **zero setup** — GitHub runs it automatically for you.

**It triggers on:**
- Every `push` to the `main` branch
- Every `pull_request` targeting `main`
- Manual trigger via the "Run workflow" button (`workflow_dispatch`)

**It performs the same stages:**
1. Checkout the repository
2. Set up Python 3.12
3. Install dependencies
4. Run the pytest test suite
5. Build the Docker image
6. Run the container and hit `/api/health` as a smoke test

### How to see it in action

1. Push this project to GitHub (see [Setting Up Git & GitHub](#-setting-up-git--github)).
2. Go to the **"Actions"** tab of your repository on GitHub.
3. You'll see the **"CI/CD Pipeline"** workflow run automatically — click it
   to watch each step execute live.

> 💡 In a real production setup, the final step would also **push the image
> to a registry** (Docker Hub / GitHub Container Registry) and deploy it to
> a live server or cloud platform using GitHub Secrets for credentials.

---

## 📡 API Reference

| Method | Endpoint         | Description                              |
|--------|------------------|-------------------------------------------|
| GET    | `/`              | Home page (HTML)                          |
| GET    | `/about`         | About page (HTML)                         |
| GET    | `/services`      | Services page (HTML)                      |
| GET    | `/contact`       | Contact page (HTML)                       |
| GET    | `/api/health`    | Health check — returns JSON status        |
| GET    | `/api/services`  | Sample services data — returns JSON list  |

Example response from `/api/services`:

```json
{
  "count": 3,
  "services": [
    { "id": 1, "name": "Web Development", "description": "Building responsive and modern websites." },
    { "id": 2, "name": "DevOps Consulting", "description": "Setting up CI/CD pipelines with Docker & Jenkins." },
    { "id": 3, "name": "Cloud Deployment", "description": "Deploying containerized apps to the cloud." }
  ]
}
```

---

## 🩹 Common Issues & Troubleshooting

- **Port 5000 already in use** — change the host port in `docker-compose.yml`
  (e.g. `"5001:5000"`) or stop whatever else is using port 5000.
- **`docker: command not found` in Jenkins** — make sure the Jenkins agent
  has Docker installed and the Jenkins user has permission to use it
  (on Linux: add the `jenkins` user to the `docker` group).
- **Tests fail with `ModuleNotFoundError: No module named 'app'`** — run
  pytest from the project root, not from inside `app/tests/`.
- **GitHub Actions can't run Docker commands** — `ubuntu-latest` runners
  come with Docker pre-installed, so this is usually only an issue with
  self-hosted runners; check the runner's Docker installation.

---

## 💡 Ideas to Extend This Project

- Push built images to **Docker Hub** or **GitHub Container Registry**.
- Add a real database (PostgreSQL/MongoDB) via docker-compose.
- Deploy the container to a cloud service (Render, AWS ECS, Azure App Service).
- Add code-quality checks (e.g. `flake8`, `black --check`) as a pipeline stage.
- Add Slack/email notifications to the Jenkins `post` block on success/failure.
- Introduce a staging vs. production environment with manual approval gates.

---

### 🎓 Presentation Tip

When demoing this project, show the flow in this order:
1. Make a small code change (e.g. edit `services.html`).
2. `git commit` and `git push`.
3. Show the **GitHub Actions** tab running automatically.
4. Show the **Jenkins** dashboard running the same stages.
5. Open `http://localhost:5000` to show the live, updated site.

This tells a complete, convincing DevOps story from code change to live
deployment — automatically.
