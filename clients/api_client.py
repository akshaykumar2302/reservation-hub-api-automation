
import logging
import requests

from config.settings import BASE_URL, REQUEST_TIMEOUT

logger = logging.getLogger(__name__)


def mask_sensitive_data(data):
    """Hide credentials and tokens before adding request data to reports."""

    sensitive_keys = {
        "password",
        "token",
        "authorization",
        "cookie",
        "set-cookie"
    }

    if isinstance(data, dict):
        safe_data = {}

        for key, value in data.items():
            if str(key).lower() in sensitive_keys:
                safe_data[key] = "***REDACTED***"
            else:
                safe_data[key] = mask_sensitive_data(value)

        return safe_data

    if isinstance(data, list):
        return [mask_sensitive_data(item) for item in data]

    return data


class ApiClient:

    def __init__(self):
        self.session = requests.Session()
        self.base_url = BASE_URL
        self.timeout = REQUEST_TIMEOUT
        self.exchange_recorder = None

    def request(self, method, endpoint, **kwargs):
        url = self.base_url + endpoint
        kwargs.setdefault("timeout", self.timeout)

        logger.info("%s %s", method.upper(), url)

        try:
            response = self.session.request(
                method=method,
                url=url,
                **kwargs
            )

            logger.info(
                "Response status: %s",
                response.status_code
            )

            if self.exchange_recorder:
                try:
                    response_body = mask_sensitive_data(response.json())
                except ValueError:
                    response_body = response.text
        
                exchange = {
                    "method": method.upper(),
                    "path": endpoint,
                    "request_params": mask_sensitive_data(
                        kwargs.get("params")
                    ),
                    "request_payload": mask_sensitive_data(
                        kwargs.get("json", kwargs.get("data"))
                    ),
                    "response_status": response.status_code,
                    "response_headers": {
                        "Content-Type": response.headers.get("Content-Type")
                    },
                    "response_body": response_body
                }

                try:
                    self.exchange_recorder(exchange)
                except Exception:
                    logger.exception(
                        "Could not attach API exchange to the test report"
                    )

            return response

        except requests.RequestException:
            logger.exception("API request failed")
            raise

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)
