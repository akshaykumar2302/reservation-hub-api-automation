
import pytest

from test_data.booking_data import generate_booking_data

@pytest.mark.crud
def test_update_booking(api, created_booking, auth_cookies):

    booking_id = created_booking["booking_id"]
    updated_payload = generate_booking_data()

    response = api.put(
        "/booking/{}".format(booking_id),
        json=updated_payload,
        cookies=auth_cookies
    )

    assert response.status_code == 200
    assert response.json() == updated_payload

    verify = api.get("/booking/{}".format(booking_id))

    assert verify.status_code == 200
    assert verify.json() == updated_payload

@pytest.mark.crud
def test_partial_update_booking(api, created_booking, auth_cookies):

    booking_id = created_booking["booking_id"]

    response = api.patch(
        "/booking/{}".format(booking_id),
        json={"firstname": "UpdatedName"},
        cookies=auth_cookies
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "UpdatedName"

@pytest.mark.negative
def test_update_without_authentication(api, created_booking):

    booking_id = created_booking["booking_id"]

    response = api.put(
        "/booking/{}".format(booking_id),
        json=generate_booking_data()
    )

    assert response.status_code in (401, 403)