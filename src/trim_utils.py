from typing import Any, Optional

from src.disk_utils import save_json, get_trimmed_game_ratings_fname
from src.logger import setup_logger
from src.products import load_slugs_dict
from src.ratings import is_a_valid_rating

logger = setup_logger()


def trim_game_ratings(
    game_ratings: dict[str, Optional[dict[str, Any]]], export_to_json: bool = False
) -> dict[str, dict[str, Any]]:
    trimmed_dict: dict[str, dict[str, Any]] = dict()

    for id, rating in game_ratings.items():
        if is_a_valid_rating(rating):
            trimmed_dict[id] = rating

    if export_to_json:
        save_json(trimmed_dict, get_trimmed_game_ratings_fname())

    return trimmed_dict


def trim_sandbox_ids_dict(sandbox_ids_dict: dict[str, Optional[str]]) -> dict[str, str]:
    slugs_for_base_games = load_slugs_dict()

    trimmed_dict: dict[str, str] = dict()

    for slug, sandbox_id in sorted(sandbox_ids_dict.items(), key=lambda x: (len(x[0]), x[0])):
        if slug not in slugs_for_base_games and len(slugs_for_base_games) > 0:
            continue
        if sandbox_id not in trimmed_dict.values():
            s = slug.strip()
            trimmed_dict[s] = sandbox_id
        else:
            logger.warning(f"Skipping {slug}, because dict already contains id = {sandbox_id}.")

    return trimmed_dict
