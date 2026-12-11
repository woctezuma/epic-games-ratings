import os

from src.config import Config


class TestConfig:
    def test_default_values(self):
        config = Config()
        assert config.graphql_subdomain == "graphql"
        assert config.country == "FR"
        assert config.num_games_per_query == 40

    def test_from_env(self, monkeypatch):
        monkeypatch.setenv("EGS_COUNTRY", "US")
        monkeypatch.setenv("EGS_NUM_GAMES_PER_QUERY", "100")
        config = Config.from_env()
        assert config.country == "US"
        assert config.num_games_per_query == 100
