import time
import random

def retry(times=3, delay=1):
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    print(f"Attempt {attempt} failed: {e}")
                    time.sleep(delay)
            raise last_error
        return wrapper
    return decorator

@retry(times=4, delay=2)
def fetch_data():
    # simulate random failure like network error
    if random.random() < 0.7:
        raise Exception("Network Timeout ❌")
    return "Data fetched ✅"

print(fetch_data())
