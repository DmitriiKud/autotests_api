import allure
from httpx import Request, Response

from tools.http.curl import make_curl_from_request
from tools.logger import get_logger

logger = get_logger("HTTP_CLIENT")


def curl_event_hook(request: Request) -> None:
    """Attach the request as a cURL command to the Allure report."""
    curl_command = make_curl_from_request(request)
    allure.attach(
        curl_command,
        name="cURL command",
        attachment_type=allure.attachment_type.TEXT,
    )


def log_request_event_hook(request: Request) -> None:
    """Log the HTTP request method and URL."""
    logger.info("Make %s request to %s", request.method, request.url)


def log_response_event_hook(response: Response) -> None:
    """Log the HTTP response status and URL."""
    logger.info(
        "Got response %s %s from %s",
        response.status_code,
        response.reason_phrase,
        response.url,
    )
