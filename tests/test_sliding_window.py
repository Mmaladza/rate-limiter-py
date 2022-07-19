import time
from ratelimiter import SlidingWindow

def test_allows_up_to_max():
    w = SlidingWindow(max_calls=3, period=1.0)
    assert w.consume()
    assert w.consume()
    assert w.consume()
    assert not w.consume()

def test_expires_after_period():
    w = SlidingWindow(max_calls=2, period=0.1)
    w.consume(); w.consume()
    time.sleep(0.15)
    assert w.consume()

def test_remaining():
    w = SlidingWindow(max_calls=5, period=1.0)
    w.consume(); w.consume()
    assert w.remaining == 3
