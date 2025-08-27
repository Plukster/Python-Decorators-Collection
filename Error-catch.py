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