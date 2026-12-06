from unittest.mock import patch

import requests

from auth.github_oauth import revoke_token


FAKE_SECRETS = {
    "GITHUB_CLIENT_ID": "fake-id",
    "GITHUB_CLIENT_SECRET": "fake-secret",
}


def fake_response(status):
    response = requests.Response()
    response.status_code = status
    return response


def test_revoke_success():
    with patch("auth.github_oauth.st.secrets", FAKE_SECRETS), \
         patch("auth.github_oauth.requests.delete", return_value=fake_response(204)) as mock_delete:

        assert revoke_token("tok") is True

    # Right endpoint, Basic auth with the app's credentials, token in the body
    args, kwargs = mock_delete.call_args
    assert args[0] == "https://api.github.com/applications/fake-id/token"
    assert kwargs["auth"] == ("fake-id", "fake-secret")
    assert kwargs["json"] == {"access_token": "tok"}


def test_already_invalid_token_returns_false():
    with patch("auth.github_oauth.st.secrets", FAKE_SECRETS), \
         patch("auth.github_oauth.requests.delete", return_value=fake_response(422)):

        assert revoke_token("tok") is False


def test_network_error_does_not_crash():
    with patch("auth.github_oauth.st.secrets", FAKE_SECRETS), \
         patch("auth.github_oauth.requests.delete", side_effect=requests.ConnectionError):

        assert revoke_token("tok") is False
