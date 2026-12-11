import pytest

from src.bayes_ratings import compute_bayes_rating, compute_prior


class TestComputePrior:
    def test_basic_prior(self):
        game_ratings = {
            "id1": {"averageRating": 4.0, "ratingCount": 10},
            "id2": {"averageRating": 5.0, "ratingCount": 20},
        }
        prior = compute_prior(game_ratings, verbose=False)
        assert prior["averageRating"] == pytest.approx(4.5)
        assert prior["ratingCount"] == pytest.approx(15.0)

    def test_single_game(self):
        game_ratings = {
            "id1": {"averageRating": 3.5, "ratingCount": 100},
        }
        prior = compute_prior(game_ratings, verbose=False)
        assert prior["averageRating"] == pytest.approx(3.5)
        assert prior["ratingCount"] == pytest.approx(100.0)


class TestComputeBayesRating:
    def test_basic_bayes(self):
        rating = {"averageRating": 4.0, "ratingCount": 10}
        prior = {"averageRating": 4.5, "ratingCount": 100}
        result = compute_bayes_rating(rating, prior)
        expected = (10 * 4.0 + 100 * 4.5) / (10 + 100)
        assert result == pytest.approx(expected)

    def test_zero_count(self):
        rating = {"averageRating": 0.0, "ratingCount": 0}
        prior = {"averageRating": 4.0, "ratingCount": 50}
        result = compute_bayes_rating(rating, prior)
        assert result == pytest.approx(4.0)
