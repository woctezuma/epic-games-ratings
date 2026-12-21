from typing import Iterable, Optional

from src.config import DEFAULT_CONFIG
from src.disk_utils import (
    get_duplicate_sandbox_ids_fname,
    save_json,
    get_sandbox_ids_fname,
    safe_load_json,
)
from src.logger import setup_logger
from src.query_sandbox_id import to_sandbox_id

logger = setup_logger()


def is_a_valid_sandbox_id(sandbox_id: Optional[str]) -> bool:
    is_valid = bool(sandbox_id is not None)

    return is_valid


def download_sandbox_ids_dict(
    slugs: Iterable[str], save_every: int = DEFAULT_CONFIG.save_every, verbose: bool = True
) -> dict[str, Optional[str]]:
    sandbox_ids_dict = load_sandbox_ids_dict()
    duplicate_sandbox_ids_dict = load_duplicate_sandbox_ids_dict()

    slugs = sorted(slugs, key=lambda x: (len(x), x))
    for iter, s in enumerate(slugs, start=1):
        if s in sandbox_ids_dict and is_a_valid_sandbox_id(sandbox_ids_dict[s]):
            continue
        if s in duplicate_sandbox_ids_dict and is_a_valid_sandbox_id(
            duplicate_sandbox_ids_dict[s]
        ):
            continue

        id = to_sandbox_id(s, verbose=verbose)

        if verbose and id is not None:
            logger.info(f"{s} -> {id}")

        if id is not None and id in sandbox_ids_dict.values() and s not in sandbox_ids_dict:
            duplicate_sandbox_ids_dict[s] = id
        else:
            sandbox_ids_dict[s] = id
            duplicate_sandbox_ids_dict.pop(s, None)

        if iter % save_every == 0:
            save_json(sandbox_ids_dict, get_sandbox_ids_fname())
            save_json(duplicate_sandbox_ids_dict, get_duplicate_sandbox_ids_fname())
            if verbose:
                logger.info(f"Saving {iter}/{len(slugs)}")

    save_json(sandbox_ids_dict, get_sandbox_ids_fname())
    save_json(duplicate_sandbox_ids_dict, get_duplicate_sandbox_ids_fname())
    if verbose:
        logger.info(f"Finally saving {len(slugs)}/{len(slugs)}")

    return sandbox_ids_dict


def load_sandbox_ids_dict() -> dict[str, Optional[str]]:
    sandbox_ids_dict = safe_load_json(get_sandbox_ids_fname())
    return sandbox_ids_dict


def load_duplicate_sandbox_ids_dict() -> dict[str, Optional[str]]:
    sandbox_ids_dict = safe_load_json(get_duplicate_sandbox_ids_fname())
    return sandbox_ids_dict
