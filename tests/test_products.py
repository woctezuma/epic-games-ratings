from src import products


def make_store_data(title: str, slug: str) -> dict:
    return {
        "elements": [
            {
                "title": title,
                "offerMappings": [{"pageSlug": slug}],
                "catalogNs": {"mappings": None},
            }
        ]
    }


def patch_data_folder(tmp_path, monkeypatch):
    monkeypatch.setattr(
        products,
        "get_store_data_fname",
        lambda iter_no: str(tmp_path / f"store_data_{iter_no}.json"),
    )


class TestStoreDataChunks:
    def test_load_uses_actual_chunk_indices(self, tmp_path, monkeypatch):
        patch_data_folder(tmp_path, monkeypatch)
        products.save_json(make_store_data("title-0", "slug-0"), products.get_store_data_fname(0))
        products.save_json(make_store_data("title-2", "slug-2"), products.get_store_data_fname(2))
        (tmp_path / "store_data_ignore.json").write_text("{}", encoding="utf8")

        result = products.load_slugs_dict(verbose=False)

        assert products.infer_chunk_indices() == [0, 2]
        assert result == {"slug-0": {"title-0"}, "slug-2": {"title-2"}}

    def test_download_removes_stale_chunks(self, tmp_path, monkeypatch):
        patch_data_folder(tmp_path, monkeypatch)
        for chunk_no in range(3):
            products.save_json({}, products.get_store_data_fname(chunk_no))
        monkeypatch.setattr(products, "to_store_data", lambda **kwargs: {})
        monkeypatch.setattr(products, "compute_num_queries", lambda store_data: 1)

        num_queries = products.download_store_data(verbose=False)

        assert num_queries == 1
        assert products.infer_chunk_indices() == [0]
