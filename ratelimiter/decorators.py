import functools
import time


def rate_limit(limiter, on_limit=None):
    """Decorator that applies a rate limiter to a function."""
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            if limiter.consume():
                return fn(*args, **kwargs)
            if on_limit:
                return on_limit(*args, **kwargs)
            raise RuntimeError("Rate limit exceeded")
        return wrapper
    return decorator


def throttle(calls_per_second: float):
    """Simple throttle decorator — sleeps to maintain rate."""
    min_interval = 1.0 / calls_per_second
    last = [0.0]
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            elapsed = time.monotonic() - last[0]
            if elapsed < min_interval:
                time.sleep(min_interval - elapsed)
            result  = fn(*args, **kwargs)
            last[0] = time.monotonic()
            return result
        return wrapper
    return decorator
