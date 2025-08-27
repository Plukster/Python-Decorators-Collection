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