
import pytest
import pytest_html

from clients.api_client import ApiClient
from config.settings import BOOKER_USERNAME, BOOKER_PASSWORD
from test_data.booking_data import generate_booking_data


@pytest.fixture(scope="session")
def api():
    return ApiClient()


@pytest.fixture(autouse=True)
def capture_api_exchanges(request, api):
    """Capture all API calls made during the current test."""

    exchanges = []
    request.node._api_exchanges = exchanges

    api.exchange_recorder = exchanges.append

    yield

    api.exchange_recorder = None


@pytest.fixture(scope="session")
def auth_token(api):

    response = api.post(
        "/auth",
        json={
            "username": BOOKER_USERNAME,
            "password": BOOKER_PASSWORD
        }
    )

    assert response.status_code == 200, (
        "Authentication failed. Status: {} Response: {}".format(
            response.status_code,
            response.text
        )
    )

    token = response.json().get("token")

    assert token, (
        "Token missing from authentication response: {}".format(
            response.text
        )
    )

    return token


@pytest.fixture
def auth_cookies(auth_token):
    return {"token": auth_token}


@pytest.fixture
def api_exchange(request):
    """
    Add extra information to an automatically captured API exchange.
    """

    def record_exchange(
        method,
        path,
        payload,
        response,
        additional_info=None
    ):
        exchanges = getattr(request.node, "_api_exchanges", [])

        for exchange in reversed(exchanges):
            if (
                exchange["method"] == method.upper()
                and exchange["path"] == path
                and exchange["response_status"] == response.status_code
            ):
                if additional_info:
                    exchange["additional_info"] = additional_info
                return

    return record_exchange


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when not in ("call", "setup"):
        return

    # Attach exchanges to the call report.
    # If setup failed before the test ran, attach them to setup instead.
    if report.when == "setup" and not report.failed:
        return

    exchanges = getattr(item, "_api_exchanges", [])

    if not exchanges:
        return

    extras = list(getattr(report, "extras", []))

    extras.append(
        pytest_html.extras.json(
            exchanges,
            name="API Request and Response Details"
        )
    )

    report.extras = extras


@pytest.fixture
def created_booking(api, auth_cookies):

    payload = generate_booking_data()

    response = api.post(
        "/booking",
        json=payload
    )

    assert response.status_code == 200, (
        "Booking creation failed. Status: {} Response: {}".format(
            response.status_code,
            response.text
        )
    )

    booking_id = response.json()["bookingid"]

    yield {
        "booking_id": booking_id,
        "payload": payload
    }

    try:
        api.delete(
            "/booking/{}".format(booking_id),
            cookies=auth_cookies
        )
    except Exception as error:
        print(
            "WARNING: Booking cleanup failed for ID {}: {}".format(
                booking_id,
                error
            )
        )
