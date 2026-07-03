"""
app.py
------
Main Flask application for the "Automated Website Deployment using CI/CD" project.

This file does two jobs:
1. Serves the website pages (Home, About, Services, Contact) using Flask's
   template engine (Jinja2 + HTML files stored in the 'templates' folder).
2. Exposes a small REST API (/api/services and /api/health) that returns
   sample JSON data - this simulates a real backend that a frontend
   JavaScript file could call using fetch().

Why Flask?
Flask is a lightweight Python web framework, perfect for beginners and for
demonstrating a full CI/CD pipeline without unnecessary complexity.
"""

from flask import Flask, render_template, jsonify
from datetime import datetime, timezone

# Create the Flask application instance.
# __name__ tells Flask where to look for templates/static files.
app = Flask(__name__)


# ---------------------------------------------------------------------------
# WEBSITE PAGE ROUTES (return HTML pages)
# ---------------------------------------------------------------------------

@app.route("/")
def home():
    """Home page route."""
    return render_template("index.html")


@app.route("/about")
def about():
    """About page route."""
    return render_template("about.html")


@app.route("/services")
def services():
    """Services page route."""
    return render_template("services.html")


@app.route("/contact")
def contact():
    """Contact page route."""
    return render_template("contact.html")


# ---------------------------------------------------------------------------
# REST API ROUTES (return JSON) - consumed by static/js/script.js
# ---------------------------------------------------------------------------

@app.route("/api/health")
def api_health():
    """
    Simple health-check endpoint.
    Useful for Docker/Jenkins/monitoring tools to confirm the app is alive.
    """
    return jsonify({
        "status": "ok",
        "message": "Flask backend is running fine!",
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


@app.route("/api/services")
def api_services():
    """
    Sample REST API endpoint returning JSON data.
    In a real project, this data might come from a database.
    Here we hardcode it to keep the project simple and beginner-friendly.
    """
    sample_services = [
        {
            "id": 1,
            "name": "Web Development",
            "description": "Building responsive and modern websites."
        },
        {
            "id": 2,
            "name": "DevOps Consulting",
            "description": "Setting up CI/CD pipelines with Docker & Jenkins."
        },
        {
            "id": 3,
            "name": "Cloud Deployment",
            "description": "Deploying containerized apps to the cloud."
        }
    ]
    return jsonify({
        "count": len(sample_services),
        "services": sample_services
    })


# ---------------------------------------------------------------------------
# ENTRY POINT
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # host="0.0.0.0" makes the app reachable from outside the Docker container.
    # debug=True is fine for learning/dev; turn it off in real production.
    app.run(host="0.0.0.0", port=5000, debug=True)
