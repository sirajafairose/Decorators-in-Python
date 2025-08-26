#Auto-Retry Mechanism for Network Functions

import functools
import time
import datetime


def retry(max_retries=3, delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < max_retries:
                attempt += 1
                timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                try:
                    result = func(*args, **kwargs)
                    print(f"[{timestamp}] Attempt {attempt} SUCCESS: {func.__name__} returned {result}")
                    return result
                except Exception as e:
                    print(f"[{timestamp}] Attempt {attempt} FAIL: {func.__name__} raised {e}")
                    if attempt < max_retries:
                        time.sleep(delay)  # wait before retry
            print(f"[{timestamp}] FINAL STATUS: {func.__name__} failed after {max_retries} attempts")
            return None
        return wrapper
    return decorator


# Example usage
import random

@retry(max_retries=3, delay=2)
def unstable_api_call(x):
    """Simulated API call that fails randomly"""
    if random.choice([True, False]):
        return f"Data for {x}"
    else:
        raise ValueError("Temporary error occurred")


if __name__ == "__main__":
    unstable_api_call("user_123")

