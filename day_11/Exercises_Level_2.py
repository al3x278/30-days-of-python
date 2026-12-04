# Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.
#     print(evens_and_odds(100))
#     # The number of odds are 50.
#     # The number of evens are 51.
def evens_and_odds(num):
    if type(num) != int:
        return "Please provide a valid integer."
    if num <= 0:
        return "Please provide a positive integer."
    evens = num // 2 + 1 if num % 2 == 0 else num // 2
    odds = num // 2
    return f"The number of odds are {odds}.\nThe number of evens are {evens}."

# Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number


def factorial(n):
    if type(n) != int:
        return "Please provide a valid integer."
    if n < 0:
        return "Factorial is not defined for negative numbers."
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Call your function is_empty, it takes a parameter and it checks if it is empty or not


def is_empty(param):
    return not bool(param)

# Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).


def calculate_mean(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def calculate_median(numbers):
    if not numbers:
        return None
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    if n % 2 == 0:
        return (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2
    else:
        return sorted_numbers[n // 2]


def calculate_mode(numbers):
    if not numbers:
        return None
    frequency = {}
    for num in numbers:
        frequency[num] = frequency.get(num, 0) + 1
    max_frequency = max(frequency.values())
    if max_frequency == 1:
        return None  # No mode if all numbers are unique
    modes = [num for num, freq in frequency.items() if freq == max_frequency]
    return modes


def calculate_range(numbers):
    if not numbers:
        return None
    return max(numbers) - min(numbers)


def calculate_variance(numbers):
    if not numbers:
        return None
    mean = calculate_mean(numbers)
    squared_diffs = [(x - mean) ** 2 for x in numbers]
    return sum(squared_diffs) / len(numbers)


def calculate_std(numbers):
    if not numbers:
        return None
    variance = calculate_variance(numbers)
    return variance ** 0.5

# Write a function called greet which takes a default argument, name. If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name.
#     greet()
#     # "Hello, Guest!
#     greet("Alice")
#     # "Hello, Alice!"


def greet(name="Guest"):
    print(f"Hello, {name}!")

# Create a function called show_args to take an arbitrary number of named arguments and print their names and values.
# show_args(name="Alice", age=30, city="New York")
# # Received: name: Alice, age: 30, city: New York
# show_args(name="Bob", pet="Fluffy, the bunny")
# # Received: name: Bob, pet: Fluffy, the bunny


def show_args(**kwargs):
    if not kwargs:
        print("No arguments provided.")
        return
    print(", ".join(f"{key}: {value}" for key, value in kwargs.items()))
