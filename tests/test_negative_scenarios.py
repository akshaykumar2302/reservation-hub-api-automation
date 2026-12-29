
import pytest

from test_data.booking_data import generate_booking_data


INVALID_MUTATIONS = [
    "negative_price",
    "string_price",
    "missing_firstname",
    "missing_lastname",
    "missing_bookingdates",
    "invalid_date",
    "checkout_before_checkin",
    "invalid_depositpaid",
]


def apply_mutation(payload, mutation):
    """Apply one invalid input condition to a valid booking payload."""

    if mutation == "negative_price":
        payload["totalprice"] = -100

    elif mutation == "string_price":
        payload["totalprice"] = "one hundred"

    elif mutation == "missing_firstname":
        del payload["firstname"]

    elif mutation == "missing_lastname":
        del payload["lastname"]

    elif mutation == "missing_bookingdates":
        del payload["bookingdates"]

    elif mutation == "invalid_date":
        payload["bookingdates"]["checkin"] = "not-a-date"

    elif mutation == "checkout_before_checkin":
        payload["bookingdates"]["checkin"] = "2027-01-20"
        payload["bookingdates"]["checkout"] = "2027-01-10"

    elif mutation == "invalid_depositpaid":
        payload["depositpaid"] = "yes"

    return payload


def cleanup_unexpected_booking(api, response, auth_cookies):
    """
    If an invalid request unexpectedly creates a booking,
    delete it so the shared sandbox is not polluted.
    """

    cleanup_result = "No cleanup required."

    if response.status_code != 200:
        return cleanup_result

    try:
        response_data = response.json()
        booking_id = response_data.get("bookingid")

        if not booking_id:
            return "HTTP 200 received, but no booking ID was available for cleanup."

        delete_response = api.delete(
            "/booking/{}".format(booking_id),
            cookies=auth_cookies
        )

        cleanup_result = (
            "Unexpected booking ID: {}. Cleanup HTTP status: {}. "
            "Cleanup response: {}".format(
                booking_id,
                delete_response.status_code,
                delete_response.text
            )
        )

    except (ValueError, AttributeError, TypeError) as error:
        cleanup_result = "Cleanup could not be completed: {}".format(error)

    return cleanup_result


@pytest.mark.negative
@pytest.mark.parametrize("mutation", INVALID_MUTATIONS)
def test_invalid_booking_payloads(
    api,
    auth_cookies,
    api_exchange,
    mutation
):
    payload = apply_mutation(
        generate_booking_data(),
        mutation
    )

    response = api.post("/booking", json=payload)

    cleanup_result = cleanup_unexpected_booking(
        api,
        response,
        auth_cookies
    )

    api_exchange(
        method="POST",
        path="/booking",
        payload=payload,
        response=response,
        additional_info=cleanup_result
    )

    assert response.status_code in (400, 422), (
        "Invalid booking payload was not rejected. "
        "Scenario: {}. Status: {}. Response: {}. Cleanup: {}".format(
            mutation,
            response.status_code,
            response.text,
            cleanup_result
        )
    )


@pytest.mark.negative
@pytest.mark.parametrize(
    "payload",
    [
        pytest.param({}, id="empty-object"),
        pytest.param(None, id="null-payload"),
    ]
)
def test_empty_or_null_booking_payload(
    api,
    api_exchange,
    payload
):
    response = api.post(
        "/booking",
        json=payload
    )

    api_exchange(
        method="POST",
        path="/booking",
        payload=payload,
        response=response
    )

    assert response.status_code in (400, 422), (
        "API should reject an empty or null booking payload. "
        "Payload: {}. Status: {}. Response: {}".format(
            payload,
            response.status_code,
            response.text
        )
    )
