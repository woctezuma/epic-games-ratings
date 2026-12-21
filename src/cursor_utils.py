from typing import Any

from src.config import DEFAULT_CONFIG


def get_num_games_per_query() -> int:
    return DEFAULT_CONFIG.num_games_per_query


def compute_cursor(iter_no: int) -> int:
    return iter_no * get_num_games_per_query()


def extract_num_games(store_data: dict[str, Any]) -> int:
    return store_data["paging"]["total"]


def compute_num_queries(store_data: dict[str, Any]) -> int:
    num_games = extract_num_games(store_data)
    step = get_num_games_per_query()
    num_queries = max(1, (num_games + step - 1) // step)
    return num_queries
