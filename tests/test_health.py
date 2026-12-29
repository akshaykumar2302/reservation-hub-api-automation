
import pytest

@pytest.mark.smoke
def test_api_health(api):

    response = api.get("/ping")

    assert response.status_code == 201
    assert response.text.strip() == "Created"