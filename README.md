# devops-ci-app

A minimal Flask service used to demonstrate a CI/CD pipeline with GitHub Actions,
Docker, and GitHub Container Registry (GHCR).

## Run locally

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
pylint --fail-under=9.0 app tests
```

Build and run the container:

```bash
docker build -t devops-ci-app .
docker run --rm -p 8000:8000 devops-ci-app
```

The service responds at `/` and provides a JSON health check at `/health`.
The image runs as the unprivileged `app` user.

## CI/CD pipeline

The `CI` workflow runs three required jobs in sequence: `lint` → `test` →
`image`. The image job builds the container and checks its HTTP health endpoint
and runtime user on both pull requests and pushes to `main`. Publishing to
`ghcr.io/<owner>/devops-ci-app` is restricted to pushes to `main`; tags use the
full commit SHA and `latest`.

The first publication attempt intentionally omits `packages: write` so the
GHCR permission failure can be recorded and then corrected in the practical
work. The required permission is added after that failure is reproduced.
