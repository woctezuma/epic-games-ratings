from src.config import DEFAULT_CONFIG
from src.query_game_rating import get_params_to_query_game_rating
from src.query_sandbox_id import get_params_to_query_sandbox_id
from src.query_store_data import (
    get_json_data_to_query_store_data,
    get_params_to_query_store_data,
)


class TestQueryLocale:
    def test_rating_and_sandbox_queries_use_configured_locale(self, monkeypatch):
        monkeypatch.setattr(DEFAULT_CONFIG, "locale", "fr")

        rating_params = get_params_to_query_game_rating("id")
        sandbox_params = get_params_to_query_sandbox_id("slug")

        assert rating_params["variables"]["locale"] == "fr"
        assert sandbox_params["variables"]["locale"] == "fr"

    def test_store_queries_use_configured_locale(self, monkeypatch):
        monkeypatch.setattr(DEFAULT_CONFIG, "locale", "fr")

        preset_params = get_params_to_query_store_data(0)
        custom_query = get_json_data_to_query_store_data(0, verbose=False)["query"]

        assert preset_params["variables"]["locale"] == "fr"
        assert 'locale: "fr"' in custom_query
