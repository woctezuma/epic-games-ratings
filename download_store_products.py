import argparse
import logging

from src.logger import setup_logger
from src.products import download_store_data, load_slugs_dict

logger = setup_logger()


def main() -> None:
    parser = argparse.ArgumentParser(description="Download store products from Epic Games Store.")
    parser.add_argument("--preset", action="store_true", help="Use preset GraphQL operation.")
    parser.add_argument("--include-dlc", action="store_true", help="Include DLC in the search.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output.")
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress output.")
    args = parser.parse_args()

    if args.quiet:
        logger.setLevel(logging.ERROR)
    elif args.verbose:
        logger.setLevel(logging.DEBUG)

    num_queries = download_store_data(
        use_preset_operation=args.preset, include_dlc=args.include_dlc, verbose=not args.quiet
    )
    load_slugs_dict(num_chunks=num_queries, verbose=not args.quiet)


if __name__ == "__main__":
    main()
