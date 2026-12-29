
import pytest

@pytest.mark.crud
def test_delete_booking(api, auth_cookies):

    response = api.post(
        "/booking",
        json={
            "firstname": "Delete",
            "lastname": "Test",
            "totalprice": 100,
            "depositpaid": True,
            "bookingdates": {
                "checkin": "2027-01-05",
                "checkout": "2027-01-10"
            },
            "additionalneeds": "None"
        }
    )

    assert response.status_code == 200

    booking_id = response.json()["bookingid"]

    delete_response = api.delete(
        "/booking/{}".format(booking_id),
        cookies=auth_cookies
    )

    assert delete_response.status_code == 201

    verify = api.get("/booking/{}".format(booking_id))

    assert verify.status_code == 404

@pytest.mark.negative
def test_delete_without_authentication(api, created_booking):

    booking_id = created_booking["booking_id"]

    response = api.delete(
        "/booking/{}".format(booking_id)
    )

    assert response.status_code in (401, 403)