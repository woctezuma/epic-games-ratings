import pytest

from src.cursor_utils import compute_cursor, compute_num_queries, extract_num_games


class TestComputeCursor:
    def test_first_page(self):
        assert compute_cursor(0) == 0

    def test_second_page(self):
        assert compute_cursor(1) == 40

    def test_tenth_page(self):
        assert compute_cursor(10) == 400


class TestExtractNumGames:
    def test_extract_total(self):
        store_data = {"paging": {"count": 40, "total": 500}}
        assert extract_num_games(store_data) == 500


class TestComputeNumQueries:
    def test_exact_division(self):
        store_data = {"paging": {"count": 40, "total": 400}}
        assert compute_num_queries(store_data) == 10

    def test_zero_total(self):
        store_data = {"paging": {"count": 0, "total": 0}}
        assert compute_num_queries(store_data) == 1

    def test_partial_page(self):
        store_data = {"paging": {"count": 40, "total": 401}}
        assert compute_num_queries(store_data) == 11

    def test_small_total(self):
        store_data = {"paging": {"count": 10, "total": 10}}
        assert compute_num_queries(store_data) == 1
