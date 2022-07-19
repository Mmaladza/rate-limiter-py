import time
from ratelimiter import TokenBucket

def test_consumes_tokens():
    b = TokenBucket(rate=100, capacity=5)
    assert b.consume()
    assert b.consume()
    assert round(b.available, 0) == 3

def test_rejects_when_empty():
    b = TokenBucket(rate=1, capacity=2)
    b.consume(); b.consume()
    assert not b.consume()

def test_refills_over_time():
    b = TokenBucket(rate=100, capacity=10)
    for _ in range(10): b.consume()
    time.sleep(0.05)
    assert b.consume()

def test_large_consume():
    b = TokenBucket(rate=10, capacity=5)
    assert not b.consume(10)
