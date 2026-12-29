
import pytest

from test_data.booking_data import generate_booking_data

@pytest.mark.crud
@pytest.mark.smoke
def test_create_booking(api):

    payload = generate_booking_data()

    response = api.post("/booking", json=payload)

    assert response.status_code == 200

    body = response.json()

    assert body.get("bookingid") is not None
    assert body["booking"] == payload

@pytest.mark.crud
def test_create_booking_zero_price(api):

    payload = generate_booking_data()
    payload["totalprice"] = 0

    response = api.post("/booking", json=payload)

    assert response.status_code == 200

    body = response.json()

    assert body["booking"]["totalprice"] == 0

@pytest.mark.crud
def test_create_booking_without_additional_needs(api):

    payload = generate_booking_data()
    del payload["additionalneeds"]

    response = api.post("/booking", json=payload)

    assert response.status_code == 200

    assert response.json().get("bookingid") is not None