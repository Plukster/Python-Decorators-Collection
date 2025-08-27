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