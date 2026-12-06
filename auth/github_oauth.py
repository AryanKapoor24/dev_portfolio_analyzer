import streamlit as st
import requests


def get_github_login_url():
    client_id = st.secrets["GITHUB_CLIENT_ID"]

    # Set GITHUB_REDIRECT_URI in secrets when deployed
    # (e.g. https://your-app.streamlit.app)
    redirect_uri = st.secrets.get(
        "GITHUB_REDIRECT_URI",
        "http://localhost:8501"
    )

    url = (
        "https://github.com/login/oauth/authorize"
        f"?client_id={client_id}"
        f"&redirect_uri={redirect_uri}"
        f"&prompt=select_account"
        "&scope=read:user%20repo"
    )

    return url


def exchange_code_for_token(code):
    response = requests.post(
        "https://github.com/login/oauth/access_token",
        data={
            "client_id": st.secrets["GITHUB_CLIENT_ID"],
            "client_secret": st.secrets["GITHUB_CLIENT_SECRET"],
            "code": code,
        },
        headers={
            "Accept": "application/json"
        },
    )

    return response.json()


def revoke_token(access_token):
    # Tell GitHub to kill this token, so it can't be used again
    client_id = st.secrets["GITHUB_CLIENT_ID"]

    try:
        response = requests.delete(
            f"https://api.github.com/applications/{client_id}/token",
            auth=(client_id, st.secrets["GITHUB_CLIENT_SECRET"]),
            json={"access_token": access_token},
            headers={"Accept": "application/vnd.github+json"},
            timeout=10,
        )
        # 204 = revoked; 404/422 = token was already invalid
        return response.status_code == 204

    except requests.RequestException:
        # Network problem: logout must still work
        return False