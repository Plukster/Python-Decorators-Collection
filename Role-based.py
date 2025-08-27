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