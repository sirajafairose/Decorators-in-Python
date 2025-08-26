#Smart Logger with File Writing

import functools
import datetime


def log_output(level="INFO"):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            try:
                result = func(*args, **kwargs)
                log_message = (f"[{timestamp}] [{level}] Function: {func.__name__} "
                               f"Args: {args}, Kwargs: {kwargs}, Result: {result}\n")
                with open("log.txt", "a") as f:
                    f.write(log_message)
                return result
            except Exception as e:
                log_message = (f"[{timestamp}] [ERROR] Function: {func.__name__} "
                               f"Args: {args}, Kwargs: {kwargs}, Exception: {e}\n")
                with open("log.txt", "a") as f:
                    f.write(log_message)
                raise
        return wrapper
    return decorator


# Example usage
@log_output(level="DEBUG")
def add(x, y):
    return x + y


@log_output(level="INFO")
def greet(name):
    return f"Hello, {name}!"


# --- Demo ---
if __name__ == "__main__":
    print(add(3, 5))
    print(greet("Alice"))

    try:
        print(add(10, "oops"))  # This will trigger logging of ERROR
    except Exception:
        pass
