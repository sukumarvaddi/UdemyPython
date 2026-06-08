def fibonacci(n:int) -> int | None:
    """Returns the nth Fibonacci number for non-negative n."""
    if n < 0:
        return None

    def helper(k:int, memo:dict):
        if k <= 1:
            return k
        if k not in memo:
            memo[k] = helper(k - 1, memo) + helper(k - 2, memo)
        return memo[k]
    return helper(n, {})

value = fibonacci(-2)
if value is not None:
    print(value)
else:
    print("Call the function fibonacci with a positive integer or 0")