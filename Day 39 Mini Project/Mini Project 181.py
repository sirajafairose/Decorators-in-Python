#Execution Time Benchmarking Tool

import functools
import time
import datetime


def timeit(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"[{timestamp}] Starting '{func.__name__}'...")
        
        result = func(*args, **kwargs)
        
        end_time = time.time()
        duration = end_time - start_time
        print(f"[{timestamp}] Finished '{func.__name__}' in {duration:.4f} seconds")
        
        return result
    return wrapper


# Example critical functions
@timeit
def heavy_computation(n):
    """Simulates a CPU-heavy computation"""
    total = 0
    for i in range(n):
        total += i ** 2
    return total


@timeit
def simulated_api_call():
    """Simulates an API delay"""
    time.sleep(2)
    return "API response"


# Demo
if __name__ == "__main__":
    heavy_computation(10_0000)
    simulated_api_call()
