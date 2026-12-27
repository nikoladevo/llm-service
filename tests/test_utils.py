from unittest.mock import patch

import pytest

from llm_service.todo import utils


def test_timer_decorator():
    @utils.timer
    def mock_func():
        return 1

    assert mock_func() == 1
    assert mock_func.__name__ == "mock_func"


def test_retry_decorator():
    @utils.retry()
    def mock_func():
        return 1

    assert mock_func() == 1
    assert mock_func.__name__ == "mock_func"


@patch("time.sleep")
def test_retry_raises_after_max_attempts(mock_sleep):
    attempts = 0
    times = 3

    @utils.retry(times=times)
    def test_retry_func():
        nonlocal attempts
        attempts += 1
        raise ValueError("test error")

    with pytest.raises(ValueError, match="test error"):
        test_retry_func()

    assert test_retry_func.__name__ == "test_retry_func"
    assert attempts == times


@pytest.mark.parametrize(
    "times",
    [
        0,
        -1,
        None,
    ],
)
@patch("time.sleep")
def test_retry_with_negative_times(mock_sleep, times):
    attempts = 0

    @utils.retry(times=times)
    def test_retry_func():
        nonlocal attempts
        attempts += 1
        raise ValueError("test error")

    with pytest.raises(ValueError, match="test error"):
        test_retry_func()

    assert test_retry_func.__name__ == "test_retry_func"
    assert attempts == 1
