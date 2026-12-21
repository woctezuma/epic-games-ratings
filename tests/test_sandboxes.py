from unittest.mock import Mock

from src import sandboxes


def patch_download(monkeypatch, sandbox_ids, duplicate_ids, lookup):
    monkeypatch.setattr(sandboxes, "load_sandbox_ids_dict", lambda: sandbox_ids)
    monkeypatch.setattr(sandboxes, "load_duplicate_sandbox_ids_dict", lambda: duplicate_ids)
    monkeypatch.setattr(sandboxes, "to_sandbox_id", lookup)
    monkeypatch.setattr(sandboxes, "save_json", Mock())


class TestDownloadSandboxIdsDict:
    def test_failed_lookup_is_not_marked_as_duplicate(self, monkeypatch):
        sandbox_ids = {"existing": None}
        duplicate_ids = {}
        patch_download(monkeypatch, sandbox_ids, duplicate_ids, Mock(return_value=None))

        result = sandboxes.download_sandbox_ids_dict(["new-slug"], verbose=False)

        assert result == {"existing": None, "new-slug": None}
        assert duplicate_ids == {}

    def test_invalid_duplicate_entry_is_retried(self, monkeypatch):
        sandbox_ids = {}
        duplicate_ids = {"slug": None}
        patch_download(monkeypatch, sandbox_ids, duplicate_ids, Mock(return_value="id"))

        result = sandboxes.download_sandbox_ids_dict(["slug"], verbose=False)

        assert result == {"slug": "id"}
        assert duplicate_ids == {}

    def test_actual_duplicate_is_recorded(self, monkeypatch):
        sandbox_ids = {"existing": "shared"}
        duplicate_ids = {}
        patch_download(monkeypatch, sandbox_ids, duplicate_ids, Mock(return_value="shared"))

        result = sandboxes.download_sandbox_ids_dict(["new-slug"], verbose=False)

        assert result == {"existing": "shared"}
        assert duplicate_ids == {"new-slug": "shared"}

    def test_empty_input(self, monkeypatch):
        lookup = Mock()
        patch_download(monkeypatch, {}, {}, lookup)

        result = sandboxes.download_sandbox_ids_dict([], verbose=True)

        assert result == {}
        lookup.assert_not_called()
