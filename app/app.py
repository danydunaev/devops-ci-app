"""HTTP endpoints for the DevOps CI demo application."""

from flask import Flask, jsonify


app = Flask(__name__)


@app.get("/")
def index():
    """Return a short welcome message."""
    return jsonify(message="Hello from devops-ci-app")


@app.get("/health")
def health():
    """Return the application health status."""
    return jsonify(status="unhealthy")
