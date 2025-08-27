import time
from collections import defaultdict
from functools import wraps

def rate_limit(calls_per_minute=10):
    def decorator(func):
        # Store call times for each function
        call_times = defaultdict(list)
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            current_time = time.time()
            func_name = func.__name__
            
            # Remove calls older than 1 minute
            call_times[func_name] = [
                t for t in call_times[func_name] 
                if current_time - t < 60
            ]
            
            # Check if we've exceeded the limit
            if len(call_times[func_name]) >= calls_per_minute:
                raise Exception(f"Rate limit exceeded for {func_name}. Max {calls_per_minute} calls per minute.")
            
            # Record this call
            call_times[func_name].append(current_time)
            
            return func(*args, **kwargs)
        
        return wrapper
    return decorator

# Example usage:
@rate_limit(calls_per_minute=3)
def api_call():
    print("API call executed")

# Test cases:
for i in range(5):
    try:
        api_call()
        time.sleep(0.1)  # Small delay to avoid immediate rate limiting
    except Exception as e:
        print(f"Error: {e}")