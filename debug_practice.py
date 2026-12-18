
def add_numbers(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total


numbers = [1, 2, 3, 4, 5]
result = add_numbers(numbers)
print("Total:", result)
