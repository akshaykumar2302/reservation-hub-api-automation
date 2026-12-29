
from datetime import date, timedelta
import uuid

def generate_booking_data():

    unique_id = uuid.uuid4().hex[:8]

    checkin = date.today() + timedelta(days=5)
    checkout = checkin + timedelta(days=5)

    return {
        "firstname": "Test",
        "lastname": "User_" + unique_id,
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": checkin.isoformat(),
            "checkout": checkout.isoformat()
        },
        "additionalneeds": "Breakfast"
    }

def generate_invalid_booking_data():

    return {
        "firstname": "",
        "lastname": "",
        "totalprice": -100,
        "depositpaid": "invalid",
        "bookingdates": {
            "checkin": "invalid-date",
            "checkout": "invalid-date"
        },
        "additionalneeds": ""
    }