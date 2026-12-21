from typing import Any, Iterable, Optional

from src.config import DEFAULT_CONFIG
from src.disk_utils import save_json, get_game_ratings_fname, safe_load_json
from src.logger import setup_logger
from src.query_game_rating import to_game_rating

logger = setup_logger()


def has_a_valid_field_value(rating: dict[str, Any], keyword: str) -> bool:
    return bool(keyword in rating and rating[keyword] is not None)


def is_a_valid_rating(rating: Optional[dict[str, Any]]) -> bool:
    is_valid = (
        bool(rating is not None)
        and has_a_valid_field_value(rating, "averageRating")
        and has_a_valid_field_value(rating, "ratingCount")
    )

    return is_valid


def download_game_ratings(
    sandbox_ids: Iterable[str], save_every: int = DEFAULT_CONFIG.save_every, verbose: bool = True
) -> dict[str, Optional[dict[str, Any]]]:
    game_ratings = load_game_ratings()
    sandbox_ids = list(sandbox_ids)

    for iter, id in enumerate(sandbox_ids, start=1):
        if id in game_ratings and is_a_valid_rating(game_ratings[id]):
            continue

        rating = to_game_rating(id, verbose=verbose)

        if verbose and rating is not None:
            logger.info(f"{id} -> {rating}")

        game_ratings[id] = rating

        if iter % save_every == 0:
            save_json(game_ratings, get_game_ratings_fname())
            if verbose:
                logger.info(f"Saving {iter}/{len(sandbox_ids)}")

    save_json(game_ratings, get_game_ratings_fname())
    if verbose:
        logger.info(f"Finally saving {len(sandbox_ids)}/{len(sandbox_ids)}")

    return game_ratings


def load_game_ratings() -> dict[str, Any]:
    game_ratings = safe_load_json(get_game_ratings_fname())
    return game_ratings
