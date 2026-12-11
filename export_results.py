import argparse
import logging

from src.logger import setup_logger
from src.rankings import aggregate_ranking, export_ranking_to_csv
from src.ratings import load_game_ratings
from src.sandboxes import load_sandbox_ids_dict
from src.trim_utils import trim_game_ratings, trim_sandbox_ids_dict

logger = setup_logger()


def main() -> None:
    parser = argparse.ArgumentParser(description="Export game rankings to CSV.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output.")
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress output.")
    args = parser.parse_args()

    if args.quiet:
        logger.setLevel(logging.ERROR)
    elif args.verbose:
        logger.setLevel(logging.DEBUG)

    sandbox_ids_dict = load_sandbox_ids_dict()
    sandbox_ids_dict = trim_sandbox_ids_dict(sandbox_ids_dict)

    game_ratings = load_game_ratings()
    game_ratings = trim_game_ratings(game_ratings, export_to_json=False)

    ranking = aggregate_ranking(sandbox_ids_dict, game_ratings)
    export_ranking_to_csv(ranking)


if __name__ == "__main__":
    main()
