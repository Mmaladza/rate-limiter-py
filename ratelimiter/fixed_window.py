import time
import threading


class FixedWindow:
    """Fixed window counter rate limiter."""

    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period    = period
        self._count    = 0
        self._window   = time.monotonic()
        self._lock     = threading.Lock()

    def consume(self) -> bool:
        now = time.monotonic()
        with self._lock:
            if now - self._window >= self.period:
                self._window = now
                self._count  = 0
            if self._count < self.max_calls:
                self._count += 1
                return True
            return False
