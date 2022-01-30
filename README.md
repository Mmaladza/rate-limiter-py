# rate-limiter-py

Token bucket and sliding window rate limiters.

```python
from ratelimiter import TokenBucket
limiter = TokenBucket(rate=10, capacity=20)
if limiter.consume():
    process_request()
```
