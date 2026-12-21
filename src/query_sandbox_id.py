from typing import Any, Optional

from src.api import send_post_request_to_api
from src.config import DEFAULT_CONFIG


def get_params_to_query_sandbox_id(page_slug: str) -> dict[str, Any]:
    params = {
        "operationName": "getMappingByPageSlug",
        "variables": {"pageSlug": page_slug, "locale": DEFAULT_CONFIG.locale},
        "extensions": {
            "persistedQuery": {
                "version": 1,
                "sha256Hash": "781fd69ec8116125fa8dc245c0838198cdf5283e31647d08dfa27f45ee8b1f30",
            }
        },
    }

    return params


def to_sandbox_id(page_slug: str, verbose: bool = True) -> Optional[str]:
    params = get_params_to_query_sandbox_id(page_slug)
    data = send_post_request_to_api(params, verbose=verbose)
    try:
        sandbox_id = data["data"]["StorePageMapping"]["mapping"]["sandboxId"]
    except (TypeError, KeyError):
        sandbox_id = None
    return sandbox_id
