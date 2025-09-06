def large_power(base, exponent):
    result = base ** exponent
    if result > 5000:
        return True
    else:
        return False

# --- Test the function ---
print(large_power(2, 13))   # 8192 → True
print(large_power(2, 12))   # 4096 → False
print(large_power(10, 3))   # 1000 → False
print(large_power(20, 4))   # 160000 → True

