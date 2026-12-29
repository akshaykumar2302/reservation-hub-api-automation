
import json
import pytest

from jsonschema import validate, FormatChecker

@pytest.mark.schema
@pytest.mark.regression
def test_booking_response_schema(api, created_booking):

    booking_id = created_booking["booking_id"]

    response = api.get(
        "/booking/{}".format(booking_id)
    )

    assert response.status_code == 200

    with open(
        "schemas/booking_schema.json",
        "r",
        encoding="utf-8"
    ) as schema_file:

        schema = json.load(schema_file)

    validate(
        instance=response.json(),
        schema=schema,
        format_checker=FormatChecker()
    )