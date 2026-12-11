import argparse
import logging

from src.logger import setup_logger
from src.products import load_slugs_dict
from src.sandboxes import download_sandbox_ids_dict

logger = setup_logger()


def main() -> None:
    parser = argparse.ArgumentParser(description="Download sandbox IDs from Epic Games Store.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable verbose output.")
    parser.add_argument("-q", "--quiet", action="store_true", help="Suppress output.")
    args = parser.parse_args()

    if args.quiet:
        logger.setLevel(logging.ERROR)
    elif args.verbose:
        logger.setLevel(logging.DEBUG)

    slugs_dict = load_slugs_dict(num_chunks=None, verbose=not args.quiet)
    products = set(slugs_dict.keys())

    download_sandbox_ids_dict(products, verbose=not args.quiet)


if __name__ == "__main__":
    main()
