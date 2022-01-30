import time
import threading
from collections import deque


class SlidingWindow:
    """Sliding window rate limiter. Thread-safe."""

    def __init__(self, max_calls: int, period: float):
        """
        Args:
            max_calls: max allowed calls in the window
            period:    window size in seconds
        """
        self.max_calls = max_calls
        self.period    = period
        self._calls    = deque()
        self._lock     = threading.Lock()

    def consume(self) -> bool:
        now = time.monotonic()
        with self._lock:
            # evict expired
            while self._calls and self._calls[0] <= now - self.period:
                self._calls.popleft()
            if len(self._calls) < self.max_calls:
                self._calls.append(now)
                return True
            return False

    @property
    def remaining(self) -> int:
        now = time.monotonic()
        with self._lock:
            while self._calls and self._calls[0] <= now - self.period:
                self._calls.popleft()
            return max(0, self.max_calls - len(self._calls))

    def reset_at(self) -> float:
        """Seconds until oldest call expires."""
        with self._lock:
            if not self._calls:
                return 0.0
            return max(0.0, self._calls[0] + self.period - time.monotonic())
