"""HTTP endpoints for the DevOps CI demo application."""

from flask import Flask, jsonify


app = Flask(__name__)

APP_VERSION = "1.1.0-dunaev"


@app.get("/")
def index():
    """Return a short welcome message."""
    return jsonify(message="Hello from devops-ci-app", version=APP_VERSION)


@app.get("/health")
def health():
    """Return the application health status."""
    return jsonify(status="ok")
