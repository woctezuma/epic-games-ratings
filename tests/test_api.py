from unittest.mock import Mock

import pytest
import requests

from src import api


def make_response(status_code: int, payload: dict | None = None) -> Mock:
    response = Mock()
    response.status_code = status_code
    response.ok = 200 <= status_code < 400
    response.json.return_value = payload
    response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        f"Status code = {status_code}"
    )
    return response


@pytest.fixture
def post(monkeypatch):
    post = Mock()
    monkeypatch.setattr(api.requests, "post", post)
    monkeypatch.setattr(api.time, "sleep", Mock())
    monkeypatch.setattr(api.DEFAULT_CONFIG, "max_retries", 3)
    return post


class TestSendPostRequestToApi:
    @pytest.mark.parametrize("status_code", [429, 500, 503])
    def test_retries_transient_status_codes(self, status_code, post):
        post.side_effect = [make_response(status_code), make_response(200, {"data": {}})]

        result = api.send_post_request_to_api({}, verbose=False)

        assert result == {"data": {}}
        assert post.call_count == 2

    def test_returns_none_after_retry_exhaustion(self, post):
        post.return_value = make_response(500)

        result = api.send_post_request_to_api({}, verbose=False)

        assert result is None
        assert post.call_count == 3

    def test_does_not_retry_client_errors(self, post):
        response = make_response(400)
        post.return_value = response

        result = api.send_post_request_to_api({}, verbose=False)

        assert result is None
        assert post.call_count == 1
        response.raise_for_status.assert_not_called()
