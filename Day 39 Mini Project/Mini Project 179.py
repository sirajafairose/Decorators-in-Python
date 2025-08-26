#Role-Based Access Control System

import functools
import datetime

# Simulated current user (could be from session, token, etc.)
current_user = {"username": "alice", "role": "user"}


def access_control(required_role):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            user_role = current_user.get("role")

            if user_role != required_role:
                print(f"[{timestamp}] ACCESS DENIED: User '{current_user['username']}' "
                      f"with role '{user_role}' tried to access '{func.__name__}' "
                      f"(requires '{required_role}')")
                return None  # or raise PermissionError
            else:
                print(f"[{timestamp}] ACCESS GRANTED: '{func.__name__}' executed by '{current_user['username']}'")
                return func(*args, **kwargs)
        return wrapper
    return decorator


# Example protected functions
@access_control("admin")
def delete_user(user_id):
    """Simulate deleting a user"""
    print(f"User {user_id} has been deleted.")


@access_control("user")
def view_dashboard():
    """Simulate viewing a dashboard"""
    print("Dashboard displayed.")


# --- Demo ---
if __name__ == "__main__":
    view_dashboard()     # Should work (role=user)
    delete_user(101)     # Should be blocked (role mismatch)

