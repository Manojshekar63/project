def check_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Test cases
print(check_even(4))    # Expected: "Even"
print(check_even(0))    # Expected: "Even"
print(check_even(-2))   # Expected: "Even"
print(check_even(1))    # Expected: "Odd"
print(check_even(1000000)) # Expected: "Even"