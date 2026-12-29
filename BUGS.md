# API Defect Tracker — Reservation Hub

**Environment:** https://restful-booker.herokuapp.com  
**Test framework:** Python, pytest, requests  
**Evidence date:** 29 December 2026  
**Test file:** `tests/test_negative_scenarios.py`

---

## BUG-001 — API accepts negative booking prices

- **Endpoint:** `POST /booking`
- **Severity:** High
- **Priority:** P1
- **Status:** Reproduced

### Preconditions
The API is reachable. Authentication is not required to create a booking.

### Steps to reproduce
1. Send a valid booking request.
2. Set `totalprice` to a negative number.
3. Inspect the response.

### Request

```bash
curl -i -X POST "https://restful-booker.herokuapp.com/booking" \
-H "Content-Type: application/json" \
-d '{
  "firstname": "Test",
  "lastname": "NegativePrice",
  "totalprice": -100,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2027-01-03",
    "checkout": "2027-01-08"
  },
  "additionalneeds": "Breakfast"
}'
```

### Expected result
The API should reject the request with HTTP 400 or 422 and should not create a booking with a negative price.

### Actual result
HTTP 200. The response contained a successfully created booking with `totalprice: -100`.

### Business impact
A negative booking amount can result in incorrect booking values, inaccurate financial calculations, and potential financial inconsistencies.

---

## BUG-002 — API accepts checkout dates earlier than check-in dates

- **Endpoint:** `POST /booking`
- **Severity:** High
- **Priority:** P1
- **Status:** Reproduced

### Preconditions
The API is reachable.

### Steps to reproduce
1. Submit a booking with valid customer details.
2. Set the check-in date to 20 January 2027.
3. Set the checkout date to 10 January 2027.
4. Inspect the response.

### Request

```bash
curl -i -X POST "https://restful-booker.herokuapp.com/booking" \
-H "Content-Type: application/json" \
-d '{
  "firstname": "Test",
  "lastname": "InvalidDateOrder",
  "totalprice": 150,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2027-01-20",
    "checkout": "2027-01-10"
  },
  "additionalneeds": "Breakfast"
}'
```

### Expected result
The API should reject the request with HTTP 400 or 422 because checkout must not be earlier than check-in.

### Actual result
HTTP 200. The API accepted the request and returned a booking containing the reversed date range.

### Business impact
Invalid booking periods can cause incorrect availability calculations, reservation conflicts, and unreliable booking records.

---

## BUG-003 — API returns HTTP 500 for missing required booking fields

- **Endpoint:** `POST /booking`
- **Severity:** Medium
- **Priority:** P2
- **Status:** Reproduced

### Preconditions
The API is reachable.

### Steps to reproduce
1. Prepare a valid booking payload.
2. Remove the `firstname` field.
3. Submit the request.
4. Repeat with `lastname` or `bookingdates` removed.

### Request

```bash
curl -i -X POST "https://restful-booker.herokuapp.com/booking" \
-H "Content-Type: application/json" \
-d '{
  "lastname": "MissingFirstName",
  "totalprice": 150,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2027-01-03",
    "checkout": "2027-01-08"
  },
  "additionalneeds": "Breakfast"
}'
```

### Expected result
The API should return a controlled HTTP 400 or 422 validation response explaining which required field is missing.

### Actual result
HTTP 500 Internal Server Error.

The same result was observed when `lastname` or `bookingdates` was omitted.

### Business impact
Invalid client or partner requests cause unhandled server errors instead of predictable validation responses. This makes integration failures harder to diagnose and can indicate insufficient server-side input validation.

---

## Additional observations

The following behaviours were also observed during automated execution. They are retained as additional test evidence rather than separate primary defect reports.

| Scenario | Observed result |
|---|---|
| String supplied as `totalprice` | HTTP 200; response contained `totalprice: null` |
| Malformed check-in date | HTTP 200; response contained `checkin: "0NaN-aN-aN"` |
| Invalid `depositpaid` value (`"yes"`) | HTTP 200; response contained `depositpaid: true` |
| Empty JSON object | HTTP 500 |
| JSON `null` payload | HTTP 500 |

These behaviours should be investigated further and documented as separate defects if required by the API's validation contract.

---

## Automation evidence

- **Test file:** `tests/test_negative_scenarios.py`
- **Execution date:** 29 December 2026
- **Total test cases collected:** 27
- **Overall execution:** 17 passed, 10 failed.
- **Negative-test failures:** The 10 negative-test cases failed because the API did not reject invalid inputs with the expected validation responses.
- **Cleanup:** Five unexpectedly created bookings were identified and successfully deleted. The cleanup requests returned HTTP 201.

The negative-test assertions were intentionally retained. They were not weakened merely to achieve a passing test report because the failures represent observed API behaviour.

---

## Defect Summary

| Defect | Severity | Priority | Status |
|---|---|---|---|
| BUG-001 — Negative booking price accepted | High | P1 | Reproduced |
| BUG-002 — Checkout before check-in accepted | High | P1 | Reproduced |
| BUG-003 — Missing required fields return HTTP 500 | Medium | P2 | Reproduced |

**Conclusion:** Three primary API defects were reproduced through automated negative testing. Additional input-validation inconsistencies were also observed and retained for further investigation.