import time
import threading


class TokenBucket:
    """Token bucket rate limiter. Thread-safe."""

    def __init__(self, rate: float, capacity: float):
        """
        Args:
            rate:     tokens added per second
            capacity: max tokens in bucket
        """
        self.rate     = rate
        self.capacity = capacity
        self._tokens  = capacity
        self._last    = time.monotonic()
        self._lock    = threading.Lock()

    def _refill(self):
        now     = time.monotonic()
        elapsed = now - self._last
        self._tokens = min(self.capacity, self._tokens + elapsed * self.rate)
        self._last   = now

    def consume(self, tokens: float = 1.0) -> bool:
        with self._lock:
            self._refill()
            if self._tokens >= tokens:
                self._tokens -= tokens
                return True
            return False

    def wait_and_consume(self, tokens: float = 1.0) -> float:
        """Block until tokens are available. Returns wait time in seconds."""
        while True:
            with self._lock:
                self._refill()
                if self._tokens >= tokens:
                    self._tokens -= tokens
                    return max(0.0, self._last - time.monotonic())
            needed = (tokens - self._tokens) / self.rate
            time.sleep(min(needed, 0.05))

    @property
    def available(self) -> float:
        with self._lock:
            self._refill()
            return self._tokens
