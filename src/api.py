import time
from typing import Any, Optional

import requests

from src.config import DEFAULT_CONFIG
from src.logger import setup_logger

logger = setup_logger()


def get_graphql_api_url(subdomain: str = DEFAULT_CONFIG.graphql_subdomain) -> str:
    return f"https://{subdomain}.epicgames.com/ue/graphql"


def send_post_request_to_api(
    json_data: dict[str, Any],
    subdomain: str = DEFAULT_CONFIG.graphql_subdomain,
    verbose: bool = True,
) -> Optional[dict[str, Any]]:
    url = get_graphql_api_url(subdomain=subdomain)
    delay = DEFAULT_CONFIG.request_delay
    max_retries = DEFAULT_CONFIG.max_retries
    backoff_base = DEFAULT_CONFIG.retry_backoff_base

    for attempt in range(max_retries):
        try:
            time.sleep(delay)
            r = requests.post(url, json=json_data, timeout=30)
            if r.status_code == 429 or 500 <= r.status_code < 600:
                r.raise_for_status()
            return to_data(r, verbose=verbose)
        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                wait_time = backoff_base ** attempt
                if verbose:
                    logger.warning(
                        f"Request failed (attempt {attempt + 1}/{max_retries}): {e}. "
                        f"Retrying in {wait_time:.1f}s..."
                    )
                time.sleep(wait_time)
            else:
                if verbose:
                    logger.error(f"Request failed after {max_retries} attempts: {e}")
                return None

    return None


def to_data(response: requests.Response, verbose: bool = True) -> Optional[dict[str, Any]]:
    if response.ok:
        data = response.json()
    else:
        data = None
        if verbose:
            logger.error(f"Status code = {response.status_code}")
    return data
