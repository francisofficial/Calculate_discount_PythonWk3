def divisible_by_ten(num):
    # Step 1: Calculate remainder when num is divided by 10
    remainder = num % 10
    
    # Step 2: Check condition
    if remainder == 0:
        return True
    else:
        return False
    
print(divisible_by_ten(20))   # True (20 ÷ 10 = 2, remainder 0)
print(divisible_by_ten(25))   # False (25 ÷ 10 = 2 remainder 5)
print(divisible_by_ten(100))  # True (100 ÷ 10 = 10, remainder 0)
print(divisible_by_ten(7))    # False (7 ÷ 10 = 0 remainder 7)
