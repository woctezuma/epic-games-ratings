import argparse
import logging

from src.logger import setup_logger
from src.ratings import download_game_ratings
from src.sandboxes import load_sandbox_ids_dict

logger = setup_logger()


def main() -> None:
    parser = argparse.ArgumentParser(description="Download game ratings from Epic Games Store.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output.")
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress output.")
    args = parser.parse_args()

    if args.quiet:
        logger.setLevel(logging.ERROR)
    elif args.verbose:
        logger.setLevel(logging.DEBUG)

    sandbox_ids_dict = load_sandbox_ids_dict()
    sandbox_ids = set(sandbox_ids_dict.values())

    download_game_ratings(sandbox_ids, verbose=not args.quiet)


if __name__ == "__main__":
    main()
