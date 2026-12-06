import requests

GITHUB_API = "https://api.github.com"


class GitHubError(Exception):
    """Raised when GitHub cannot be reached or returns an unexpected error."""


def get_user_gists(username):
    url = f"{GITHUB_API}/users/{username}/gists"

    try:
        response = requests.get(url, timeout=5)
    except requests.RequestException:
        raise GitHubError("Could not reach GitHub")

    if response.status_code == 404:
        return None

    if response.status_code != 200:
        raise GitHubError(f"GitHub returned {response.status_code}")

    result = []
    for gist in response.json():
        result.append({
            "id": gist.get("id"),
            "description": gist.get("description") or "No description",
            "url": gist.get("html_url"),
        })
    return result