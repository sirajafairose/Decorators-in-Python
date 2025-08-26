#Function Call Counter

import functools
import datetime

def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] {func.__name__} called {wrapper.calls} time(s)")
        return func(*args, **kwargs)
    
    wrapper.calls = 0   # counter attribute
    wrapper.reset_count = lambda: setattr(wrapper, "calls", 0)  # reset method
    return wrapper


# Example usage
@count_calls
def greet(name):
    return f"Hello, {name}!"


@count_calls
def add(a, b):
    return a + b


# --- Demo ---
if __name__ == "__main__":
    print(greet("Alice"))
    print(greet("Bob"))
    print(add(2, 3))
    print(add(5, 7))

    # Reset count for greet
    print("\nResetting greet counter...")
    greet.reset_count()
    print(greet("Charlie"))
