
import pytest

@pytest.mark.crud
@pytest.mark.smoke
def test_get_existing_booking(api, created_booking):

    booking_id = created_booking["booking_id"]
    expected = created_booking["payload"]

    response = api.get("/booking/{}".format(booking_id))

    assert response.status_code == 200
    assert response.json() == expected

@pytest.mark.crud
def test_get_nonexistent_booking(api):

    response = api.get("/booking/999999999")

    assert response.status_code == 404

@pytest.mark.crud
def test_get_booking_ids(api):

    response = api.get("/booking")

    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.crud
def test_get_booking_with_invalid_id(api):

    response = api.get("/booking/invalid-id")

    assert response.status_code in (400, 404)