# Reservation Hub — API Automation Framework

## 1. Project Overview

A Python-based REST API automation framework developed using **Pytest and Requests** to validate the Restful-booker API.

The framework covers booking lifecycle operations, authentication, negative scenarios, boundary conditions, and response schema validation.

**Base URL:** https://restful-booker.herokuapp.com

## 2. Technology Stack

- Python 3.11
- Pytest — Test execution and parametrization
- Requests — HTTP API communication
- pytest-html — HTML test reporting
- JSON Schema — Response contract validation
- python-dotenv — Environment configuration

## 3. Project Architecture

| Directory/File | Purpose |
|---|---|
| `clients/` | Reusable API client and HTTP methods |
| `config/` | Environment variables and framework settings |
| `test_data/` | Dynamic test payload generation |
| `schemas/` | JSON response schemas |
| `tests/` | API test cases |
| `reports/` | Generated HTML reports |
| `conftest.py` | Shared fixtures, cleanup, and report integration |
| `pytest.ini` | Pytest configuration and markers |
| `BUGS.md` | Defect investigation and reports |
| `.env.example` | Example environment configuration |
| `requirements.txt` | Python dependencies |

## 4. Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd reservation-hub-api-automation
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and configure the required environment variables.

Example:

```env
BASE_URL=https://restful-booker.herokuapp.com
BOOKER_USERNAME=admin
BOOKER_PASSWORD=password123
REQUEST_TIMEOUT=10
```

Do not commit `.env` or other files containing credentials.

## 5. Execute Tests

Run the complete test suite:

```bash
pytest -v
```

Run smoke tests:

```bash
pytest -m smoke
```

Run authentication tests:

```bash
pytest -m auth
```

Run CRUD tests:

```bash
pytest -m crud
```

Run negative tests:

```bash
pytest -m negative
```

Run response schema tests:

```bash
pytest -m schema
```

Generate an HTML report:

```bash
pytest -v --html=reports/api_test_report.html --self-contained-html
```

Open the generated report on Windows:

```powershell
Start-Process reports/api_test_report.html
```

Individual test reports can also be generated:

```bash
pytest -v tests/test_auth.py --html=reports/auth_test_report.html --self-contained-html
```

```bash
pytest -v tests/test_negative_scenarios.py --html=reports/negative_test_report.html --self-contained-html
```

## 6. HTML Reporting

The framework uses `pytest-html` to generate standalone HTML test reports.

The reporting integration captures API exchanges automatically, including:

- HTTP request method and endpoint
- Request parameters and payload
- Response status code
- Response content type
- Response body
- Additional cleanup information where applicable

Sensitive fields such as passwords and authentication tokens are masked before being attached to reports.

The generated report provides test execution results and detailed API exchange information for investigation.

No Java installation or Allure CLI is required.

## 7. Test Coverage

The framework includes the following test areas:

- API health check
- Valid authentication
- Invalid authentication credentials
- Missing authentication fields
- Booking creation
- Booking retrieval
- Booking updates using PUT and PATCH
- Booking deletion
- Missing and invalid authentication for protected operations
- Invalid request payloads
- Incorrect data types
- Missing required fields
- Negative booking prices
- Invalid and reversed booking dates
- Empty and null request payloads
- Response schema validation

## 8. Test Strategy

- Reusable API methods are implemented through a centralized API client.
- Test data is generated dynamically to reduce dependency on fixed booking IDs.
- Fixtures handle shared setup and best-effort cleanup.
- Negative scenarios are parameterized to reduce duplication.
- API request and response information is captured for HTML reporting.
- Authentication details are masked in report attachments.
- Tests are designed to avoid unnecessary dependencies on previously created records.

The Restful-booker sandbox may periodically reset or experience cold starts. Test results should therefore be interpreted with the environment's availability in mind.

## 9. Defect Tracking

Reproducible API defects are documented in `BUGS.md`.

Each defect includes:

- Bug ID
- Severity and priority
- Description
- Reproduction steps
- Exact cURL request
- Expected result
- Actual result
- Business impact

The negative test suite also helps identify unexpected API behavior, including invalid data being accepted by the server.

## 10. Limitations

- The framework focuses on functional API automation and response contract validation.
- It does not represent production-scale performance or load testing.
- It does not constitute a complete security assessment.
- The test environment is an externally hosted sandbox and may be unstable.
- Negative validation expectations should be checked against the API contract before defects are formally reported.
- Cleanup is best-effort; shared sandbox resets may affect test execution.

## 11. Future Improvements

- Expand API coverage and boundary-value scenarios.
- Add more detailed request/response assertions.
- Introduce CI/CD execution through GitHub Actions or Jenkins.
- Add controlled parallel execution.
- Expand schema validation across API endpoints.
- Introduce environment-specific test configurations.