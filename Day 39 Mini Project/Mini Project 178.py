#API Request Logger

import functools
import datetime
import random

def api_logger(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            result = func(*args, **kwargs)
            status = "Success"
            return result
        except Exception as e:
            status = f"Fail ({e})"
            raise
        finally:
            print(f"[{timestamp}] Function: {func.__name__}, "
                  f"Args: {args}, Kwargs: {kwargs}, Status: {status}")
    return wrapper


# Example simulated API calls
@api_logger
def fetch_user(user_id):
    """Simulate fetching a user by ID"""
    if random.choice([True, False]):
        return {"id": user_id, "name": "John Doe"}
    else:
        raise ValueError("User not found")


@api_logger
def process_payment(amount, currency="USD"):
    """Simulate processing a payment"""
    if amount <= 0:
        raise ValueError("Invalid amount")
    return {"status": "processed", "amount": amount, "currency": currency}


# Test simulation
if __name__ == "__main__":
    try:
        print(fetch_user(101))
    except Exception:
        pass

    try:
        print(process_payment(200, currency="EUR"))
    except Exception:
        pass

    try:
        print(process_payment(-50))
    except Exception:
        pass
