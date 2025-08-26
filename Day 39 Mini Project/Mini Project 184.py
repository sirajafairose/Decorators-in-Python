#Secure API Token Validator

import functools
import datetime

# Simulated request context (like from headers or session)
request_context = {"token": "secret_token"}   # try changing/removing to test


def validate_token(expected_token):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            provided_token = request_context.get("token")

            if provided_token != expected_token:
                print(f"[{timestamp}] ACCESS DENIED: Invalid or missing token for '{func.__name__}'")
                return None  # or raise PermissionError("Invalid token")
            
            print(f"[{timestamp}] ACCESS GRANTED: '{func.__name__}' executed")
            return func(*args, **kwargs)
        return wrapper
    return decorator


# Example secured functions
@validate_token("secret_token")
def get_user_data(user_id):
    return {"id": user_id, "name": "Alice"}


@validate_token("secret_token")
def process_payment(amount):
    return {"status": "success", "amount": amount}


# --- Demo ---
if __name__ == "__main__":
    print(get_user_data(101))   # ✅ Allowed
    print(process_payment(250)) # ✅ Allowed

    # Simulate invalid token
    request_context["token"] = "wrong_token"
    print(get_user_data(102))   # ❌ Denied
