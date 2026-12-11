import pytest

from src.rankings import aggregate_ranking, sort_ranking


class TestAggregateRanking:
    def test_basic_aggregation(self):
        sandbox_ids_dict = {"slug1": "id1", "slug2": "id2"}
        game_ratings = {
            "id1": {"averageRating": 4.0, "ratingCount": 10},
            "id2": {"averageRating": 5.0, "ratingCount": 20},
        }
        ranking = aggregate_ranking(sandbox_ids_dict, game_ratings)
        assert len(ranking) == 2
        slugs = {r["slug"] for r in ranking}
        assert slugs == {"slug1", "slug2"}

    def test_missing_rating_skipped(self):
        sandbox_ids_dict = {"slug1": "id1", "slug2": "id2"}
        game_ratings = {
            "id1": {"averageRating": 4.0, "ratingCount": 10},
        }
        ranking = aggregate_ranking(sandbox_ids_dict, game_ratings)
        assert len(ranking) == 1
        assert ranking[0]["slug"] == "slug1"


class TestSortRanking:
    def test_sort_descending(self):
        ranking = [
            {"slug": "a", "bayes_rating": 3.0},
            {"slug": "b", "bayes_rating": 5.0},
            {"slug": "c", "bayes_rating": 4.0},
        ]
        sorted_ranking = sort_ranking(ranking)
        assert sorted_ranking[0]["slug"] == "b"
        assert sorted_ranking[1]["slug"] == "c"
        assert sorted_ranking[2]["slug"] == "a"
