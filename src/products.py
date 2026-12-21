import glob
import pathlib
from typing import Any, Optional

from src.cursor_utils import compute_cursor, compute_num_queries
from src.disk_utils import save_json, load_json, get_store_data_fname
from src.logger import setup_logger
from src.query_store_data import to_store_data

logger = setup_logger()


def download_store_data(
    use_preset_operation: bool = False, include_dlc: bool = False, verbose: bool = True
) -> int:
    iter_no = 0
    store_data = to_store_data(
        cursor=compute_cursor(iter_no),
        use_preset_operation=use_preset_operation,
        include_dlc=include_dlc,
        verbose=verbose,
    )
    save_json(store_data, get_store_data_fname(iter_no))

    num_queries = compute_num_queries(store_data)
    logger.info(f"#queries: {num_queries}")

    for iter_no in range(1, num_queries):
        store_data = to_store_data(
            cursor=compute_cursor(iter_no),
            use_preset_operation=use_preset_operation,
            include_dlc=include_dlc,
            verbose=verbose,
        )
        save_json(store_data, get_store_data_fname(iter_no))

    for chunk_no in infer_chunk_indices():
        if chunk_no >= num_queries:
            pathlib.Path(get_store_data_fname(chunk_no)).unlink(missing_ok=True)

    return num_queries


def load_slugs_dict(
    num_chunks: Optional[int] = None, keyword: str = "pageSlug", verbose: bool = True
) -> dict[str, set[str]]:
    chunk_indices = (
        infer_chunk_indices() if num_chunks is None else list(range(num_chunks))
    )

    slugs_dict: dict[str, set[str]] = dict()

    if verbose:
        logger.info(f"Loading store data which was saved in {len(chunk_indices)} chunks.")

    for chunk_no in chunk_indices:
        store_data = load_json(get_store_data_fname(chunk_no))
        for e in store_data["elements"]:
            title = e["title"]
            offer_mapping = e["offerMappings"]
            namespace_mapping = e["catalogNs"]["mappings"]

            mappings = []
            if offer_mapping is not None:
                mappings += offer_mapping
            if namespace_mapping is not None:
                mappings += namespace_mapping

            for p in mappings:
                try:
                    slug = p[keyword]
                except KeyError:
                    continue

                if slug in slugs_dict:
                    slugs_dict[slug].add(title)
                else:
                    slugs_dict[slug] = {title}

    if verbose:
        logger.info(f"#{keyword}s = {len(slugs_dict)}")

    return slugs_dict


def infer_chunk_indices() -> list[int]:
    chunk_indices: list[int] = []
    for fname in glob.glob(get_store_data_fname("*")):
        stem = pathlib.Path(fname).stem
        try:
            chunk_indices.append(int(stem.removeprefix("store_data_")))
        except ValueError:
            continue
    return sorted(chunk_indices)


def infer_num_chunks() -> int:
    return len(infer_chunk_indices())
