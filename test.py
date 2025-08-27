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