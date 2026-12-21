from src.ratings import download_game_ratings, has_a_valid_field_value, is_a_valid_rating


class TestHasAValidFieldValue:
    def test_valid_field(self):
        rating = {"averageRating": 4.5}
        assert has_a_valid_field_value(rating, "averageRating") is True

    def test_missing_field(self):
        rating = {"averageRating": 4.5}
        assert has_a_valid_field_value(rating, "ratingCount") is False

    def test_none_value(self):
        rating = {"averageRating": None}
        assert has_a_valid_field_value(rating, "averageRating") is False


class TestIsAValidRating:
    def test_valid_rating(self):
        rating = {"averageRating": 4.5, "ratingCount": 100}
        assert is_a_valid_rating(rating) is True

    def test_none_rating(self):
        assert is_a_valid_rating(None) is False

    def test_missing_average(self):
        rating = {"ratingCount": 100}
        assert is_a_valid_rating(rating) is False

    def test_missing_count(self):
        rating = {"averageRating": 4.5}
        assert is_a_valid_rating(rating) is False

    def test_none_values(self):
        rating = {"averageRating": None, "ratingCount": None}
        assert is_a_valid_rating(rating) is False


class TestDownloadGameRatings:
    def test_empty_input(self, monkeypatch):
        monkeypatch.setattr("src.ratings.load_game_ratings", lambda: {})
        monkeypatch.setattr("src.ratings.save_json", lambda *args: None)

        result = download_game_ratings([], verbose=True)

        assert result == {}
