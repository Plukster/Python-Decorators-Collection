# Python Decorators Collection

A collection of useful Python decorators for various purposes.

## Features

### 1. Role-based Access Control
- `@is_admin` decorator that restricts function execution based on user role

### 2. Error Handling
- `@catch_errors` decorator that wraps functions in try-except blocks and reports errors

### 3. Type Checking
- `@check_types` decorator that validates input arguments and return types using type hints

### 4. Caching
- `@cache` decorator that caches function results for repeated calls with same arguments

### 5. Rate Limiting
- `@rate_limit` decorator that restricts how many times a function can be called per minute

## Usage Examples

```python
# Role-based access
@is_admin
def show_customer_receipt(user_type: str):
    print("Customer receipt displayed")

# Error handling
@catch_errors
def risky_function(data):
    return data['key']

# Type checking
@check_types
def add(a: int, b: int) -> int:
    return a + b

# Caching
@cache
def expensive_calculation(n):
    time.sleep(0.1)
    return n * n

# Rate limiting
@rate_limit(calls_per_minute=10)
def api_call():
    print("API call executed")