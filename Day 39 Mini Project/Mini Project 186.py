#Caching / Memoization Decorator

import functools
import datetime

def cache_results(func):
    cache = {}  # dictionary to store results

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # use args + kwargs as a cache key
        key = (args, frozenset(kwargs.items()))
        if key in cache:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] CACHE HIT for {func.__name__}{args}{kwargs} -> {cache[key]}")
            return cache[key]

        result = func(*args, **kwargs)
        cache[key] = result
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] CACHE MISS: Computed {func.__name__}{args}{kwargs} -> {result}")
        return result

    return wrapper


# Example expensive functions
@cache_results
def fibonacci(n):
    """Recursive Fibonacci with caching"""
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


@cache_results
def multiply(a, b):
    return a * b


# --- Demo ---
if __name__ == "__main__":
    print(fibonacci(10))   # First call → cache miss
    print(fibonacci(10))   # Second call → cache hit

    print(multiply(3, 4))  # First → miss
    print(multiply(3, 4))  # Second → hit

