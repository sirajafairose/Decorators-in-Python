#Input Type Validation System

import functools

def type_check(*expected_types):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Check positional arguments
            for arg, expected in zip(args, expected_types):
                if not isinstance(arg, expected):
                    raise TypeError(
                        f"Argument {arg!r} must be {expected.__name__}, "
                        f"got {type(arg).__name__}"
                    )
            return func(*args, **kwargs)
        return wrapper
    return decorator


# Example functions
@type_check(int, int)
def add(x, y):
    return x + y

@type_check(str, str)
def concat(a, b):
    return a + b


# --- Demo ---
if __name__ == "__main__":
    print(add(5, 10))        # ✅ Works
    print(concat("Hello, ", "World!"))  # ✅ Works

    try:
        print(add(5, "oops"))   # ❌ TypeError
    except TypeError as e:
        print("Error:", e)

    try:
        print(concat("Hello", 123))  # ❌ TypeError
    except TypeError as e:
        print("Error:", e)
