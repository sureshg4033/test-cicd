from fastapi import FastAPI, HTTPException

from app.github import GitHubError, get_user_gists

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/{username}")
def fetch_gists(username: str):
    try:
        gists = get_user_gists(username)
    except GitHubError:
        raise HTTPException(status_code=502, detail="Failed to fetch data from GitHub")

    if gists is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {"user": username, "gists": gists}