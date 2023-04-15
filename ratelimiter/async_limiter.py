import asyncio
import time


class AsyncTokenBucket:
    """Async-compatible token bucket rate limiter."""

    def __init__(self, rate: float, capacity: float):
        self.rate     = rate
        self.capacity = capacity
        self._tokens  = capacity
        self._last    = time.monotonic()
        self._lock    = asyncio.Lock()

    def _refill(self):
        now          = time.monotonic()
        self._tokens = min(self.capacity, self._tokens + (now - self._last) * self.rate)
        self._last   = now

    async def consume(self, tokens: float = 1.0) -> bool:
        async with self._lock:
            self._refill()
            if self._tokens >= tokens:
                self._tokens -= tokens
                return True
            return False

    async def wait_and_consume(self, tokens: float = 1.0):
        while not await self.consume(tokens):
            await asyncio.sleep(tokens / self.rate)
