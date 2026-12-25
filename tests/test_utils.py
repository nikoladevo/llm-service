from llm_service.todo import utils


def test_timer_decorator():
    def test_func():
        return 1

    assert utils.timer(test_func)() == 1


def test_retry_decorator():
    def test_func():
        return 1

    assert utils.retry(times=1, delay=1)(test_func)() == 1
