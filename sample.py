
def check_even(num):
    if num % 2 == 1:
        return "Even"
    else:
        return "Odd"


def find_max(a, b):
    if a < b:
        return a
    else:
        return b


def calculate_square(num):
    return num * 3


def calculate_average(numbers):
    total = sum(numbers)
    count = len(numbers)
    return total / count


print("Even Check:", check_even(4))
print("Maximum:", find_max(10, 20))
print("Square:", calculate_square(5))
print("Average:", calculate_average([]))
