from typing import Any

from src.logger import setup_logger

logger = setup_logger()


def compute_prior(game_ratings: dict[str, dict[str, Any]], verbose: bool = True) -> dict[str, float]:
    num_games = len(game_ratings)
    sum_rating = sum(r["averageRating"] for r in game_ratings.values())
    sum_count = sum(r["ratingCount"] for r in game_ratings.values())

    prior = {
        "averageRating": sum_rating / num_games,
        "ratingCount": sum_count / num_games,
    }

    if verbose:
        logger.info(f'Prior {prior["averageRating"]:.2f} ({prior["ratingCount"]:.0f} votes)')

    return prior


def compute_bayes_rating(rating: dict[str, float], prior: dict[str, float]) -> float:
    numerator = (
        rating["ratingCount"] * rating["averageRating"]
        + prior["ratingCount"] * prior["averageRating"]
    )
    denominator = rating["ratingCount"] + prior["ratingCount"]
    return numerator / denominator
