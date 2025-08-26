#Multi-Step Data Cleaner (Chained Decorators)

import functools

# --- Decorators ---

def remove_nulls(func):
    @functools.wraps(func)
    def wrapper(data):
        cleaned = [x for x in data if x is not None]
        return func(cleaned)
    return wrapper


def strip_whitespace(func):
    @functools.wraps(func)
    def wrapper(data):
        cleaned = [x.strip() if isinstance(x, str) else x for x in data]
        return func(cleaned)
    return wrapper


def to_lowercase(func):
    @functools.wraps(func)
    def wrapper(data):
        cleaned = [x.lower() if isinstance(x, str) else x for x in data]
        return func(cleaned)
    return wrapper


# --- Example usage with chained decorators ---
@remove_nulls
@strip_whitespace
@to_lowercase
def preprocess(data):
    """Final cleaned data returned here"""
    return data


# --- Demo ---
if __name__ == "__main__":
    raw_data = ["  Alice  ", None, "  BOB", " ChArLiE ", None, 123]
    cleaned = preprocess(raw_data)
    print("Raw data   :", raw_data)
    print("Cleaned    :", cleaned)
