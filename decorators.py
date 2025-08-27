## 1. Role-based Access Control Decorator

def is_admin(func):
    def wrapper(*args, **kwargs):
        user_type = kwargs.get('user_type')
        if user_type != 'admin':
            raise ValueError("Permission denied")
        return func(*args, **kwargs)
    return wrapper

# Example usage:
@is_admin
def show_customer_receipt(user_type: str):
    print("Customer receipt displayed")

# Test cases:
try:
    show_customer_receipt(user_type='user')
except ValueError as e:
    print(f"Error: {e}")

show_customer_receipt(user_type='admin')

## 2. Error Catching Decorator

def catch_errors(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            error_name = type(e).__name__
            print(f"Found 1 error during execution of your function: {error_name} {str(e)}")
    return wrapper

# Example usage:
@catch_errors
def some_function_with_risky_operation(data):
    print(data['key'])

# Test cases:
some_function_with_risky_operation({'foo': 'bar'})  # Will show error
some_function_with_risky_operation({'key': 'bar'})   # Will print "bar"

## 3. Type Checking Decorator

import inspect
from typing import get_type_hints

def check_types(func):
    def wrapper(*args, **kwargs):
        # Get function signature and type hints
        sig = inspect.signature(func)
        hints = get_type_hints(func)
        
        # Bind arguments to parameters
        bound_args = sig.bind(*args, **kwargs)
        bound_args.apply_defaults()
        
        # Check argument types
        for param_name, value in bound_args.arguments.items():
            if param_name in hints:
                expected_type = hints[param_name]
                if not isinstance(value, expected_type):
                    raise TypeError(f"Argument {param_name} must be {expected_type.__name__}, not {type(value).__name__}")
        
        # Execute function
        result = func(*args, **kwargs)
        
        # Check return type if specified
        if 'return' in hints:
            expected_return_type = hints['return']
            if not isinstance(result, expected_return_type):
                raise TypeError(f"Return value must be {expected_return_type.__name__}, not {type(result).__name__}")
        
        return result
    return wrapper

# Example usage:
@check_types
def add(a: int, b: int) -> int:
    return a + b

# Test cases:
print(add(1, 2))        # Works fine
try:
    print(add("1", "2"))   # Raises TypeError
except TypeError as e:
    print(f"Error: {e}")

## 4. Caching Decorator

def cache(func):
    cache_dict = {}
    
    def wrapper(*args, **kwargs):
        # Create a key from arguments
        key = str(args) + str(sorted(kwargs.items()))
        
        if key in cache_dict:
            print(f"Cache hit for {func.__name__}")
            return cache_dict[key]
        else:
            print(f"Executing {func.__name__}")
            result = func(*args, **kwargs)
            cache_dict[key] = result
            return result
    
    # Add cache info method
    wrapper.cache_info = lambda: f"Cache size: {len(cache_dict)}"
    wrapper.clear_cache = lambda: cache_dict.clear()
    
    return wrapper

# Example usage:
@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Test cases:
print(fibonacci(10))  # Will compute and cache
print(fibonacci(10))  # Will use cached result
print(fibonacci.cache_info())  # Shows cache info

## 5. Rate Limiter Decorator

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

# Test all decorators together
if __name__ == "__main__":
    print("=== Testing Role-based Access ===")
    @is_admin
    def show_customer_receipt(user_type: str):
        print("Customer receipt displayed")
    
    try:
        show_customer_receipt(user_type='user')
    except ValueError as e:
        print(f"Error: {e}")
    
    show_customer_receipt(user_type='admin')
    
    print("\n=== Testing Error Catching ===")
    @catch_errors
    def risky_function(data):
        return data['key']
    
    risky_function({'foo': 'bar'})
    risky_function({'key': 'bar'})
    
    print("\n=== Testing Type Checking ===")
    @check_types
    def add(a: int, b: int) -> int:
        return a + b
    
    print(add(1, 2))
    try:
        print(add("1", "2"))
    except TypeError as e:
        print(f"Error: {e}")
    
    print("\n=== Testing Caching ===")
    @cache
    def expensive_calculation(n):
        time.sleep(0.1)  # Simulate work
        return n * n
    
    print(expensive_calculation(5))
    print(expensive_calculation(5))  # Should be cached
    
    print("\n=== Testing Rate Limiting ===")
    @rate_limit(calls_per_minute=2)
    def limited_function():
        print("Function called!")
    
    try:
        for i in range(5):
            limited_function()
            time.sleep(0.1)
    except Exception as e:
        print(f"Rate limit error: {e}")