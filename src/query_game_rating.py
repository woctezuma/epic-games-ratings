from typing import Any, Optional

from src.api import send_post_request_to_api
from src.config import DEFAULT_CONFIG


def get_params_to_query_game_rating(sandbox_id: str) -> dict[str, Any]:
    params = {
        "operationName": "getProductResult",
        "variables": {"sandboxId": sandbox_id, "locale": DEFAULT_CONFIG.locale},
        "extensions": {
            "persistedQuery": {
                "version": 1,
                "sha256Hash": "4a58e53900301bcbfa5a2a576ece55ec1151c0e69cdddb66891ee18c466054ed",
            }
        },
    }

    return params


def to_game_rating(sandbox_id: str, verbose: bool = True) -> Optional[dict[str, Any]]:
    params = get_params_to_query_game_rating(sandbox_id)
    data = send_post_request_to_api(params, verbose=verbose)
    try:
        game_rating = data["data"]["RatingsPolls"]["getProductResult"]
    except (TypeError, KeyError):
        game_rating = None
    return game_rating
