# GitHub Gists API

A small HTTP API that returns a GitHub user's public gists.

## Endpoints

- `GET /<username>` returns the user's public gists
- `GET /health` returns `{"status": "ok"}`

Example:

```bash
curl http://localhost:8080/octocat
```

Errors: `404` if the user does not exist, `502` if GitHub is unreachable or returns an error.

## Run with Docker

Requires only Docker.

```bash
docker build -t gists-api .
docker run -p 8080:8080 gists-api
curl http://localhost:8080/octocat
```

`docker ps` shows `healthy` once the container is up.

## Run the tests

Requires Python 3.11+. A virtual environment keeps everything local.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

The tests mock the GitHub API, so they run offline.