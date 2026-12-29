
import pytest

from config.settings import BOOKER_USERNAME, BOOKER_PASSWORD


@pytest.mark.auth
@pytest.mark.smoke
def test_valid_authentication(api):

    response = api.post(
        "/auth",
        json={
            "username": BOOKER_USERNAME,
            "password": BOOKER_PASSWORD
        }
    )

    assert response.status_code == 200
    assert response.json().get("token")


@pytest.mark.auth
@pytest.mark.negative
def test_invalid_authentication(api):

    response = api.post(
        "/auth",
        json={
            "username": "invalid_user",
            "password": "wrong_password"
        }
    )

    assert response.status_code == 200
    assert response.json().get("reason") == "Bad credentials"


@pytest.mark.auth
@pytest.mark.negative
def test_missing_authentication_fields(api):

    response = api.post(
        "/auth",
        json={}
    )

    assert response.status_code == 200
    assert response.json().get("reason") == "Bad credentials"
