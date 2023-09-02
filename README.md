# rate-limiter-py

Thread-safe (and async-compatible) rate limiting algorithms for Python.

## Install

```bash
pip install -e .
```

## Algorithms

### Token Bucket
```python
from ratelimiter import TokenBucket
limiter = TokenBucket(rate=10, capacity=20)  # 10 req/s, burst of 20
if limiter.consume():
    handle_request()
```

### Sliding Window
```python
from ratelimiter import SlidingWindow
limiter = SlidingWindow(max_calls=100, period=60)  # 100 per minute
if limiter.consume():
    handle_request()
```

### Fixed Window
```python
from ratelimiter import FixedWindow
limiter = FixedWindow(max_calls=50, period=1.0)
```

### Decorator
```python
from ratelimiter import rate_limit, TokenBucket, throttle

limiter = TokenBucket(rate=5, capacity=5)

@rate_limit(limiter, on_limit=lambda: {"error": "too many requests"})
def api_call():
    ...

@throttle(calls_per_second=2)
def slow_function():
    ...
```

### Async
```python
from ratelimiter import AsyncTokenBucket
limiter = AsyncTokenBucket(rate=10, capacity=10)

async def handler():
    await limiter.wait_and_consume()
    ...
```

## Tests
```bash
pytest tests/ -v
```
