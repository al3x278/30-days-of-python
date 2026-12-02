# Declare a function add_two_numbers. It takes two parameters and it returns a sum.
def add_two_numbers(a, b):
    return a + b

# Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.


def area_of_circle(radius):
    return 3.14 * radius * radius

# Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. Check if all the list items are number types. If not do give a reasonable feedback.


def add_all_nums(*args):
    if all(isinstance(num, (int, float)) for num in args):
        return sum(args)
    return "All arguments must be numbers."

# Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.


def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
def check_season(month):
    month = month.capitalize().strip()
    if month in ("September", "October", "November"):
        return "Autumn"
    if month in ("December", "January", "February"):
        return "Winter"
    if month in ("March", "April", "May"):
        return "Spring"
    if month in ("June", "July", "August"):
        return "Summer"
    return "Invalid month."


# Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(a, b):
    if b[0] - a[0] == 0:
        return "Slope is undefined (vertical line)."
    return (b[1] - a[1]) / (b[0] - a[0])


# Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.
def solve_quadratic_eqn(a, b, c):
    if a == 0:
        return "Coefficient 'a' cannot be zero for a quadratic equation."
    discriminant = b ** 2 - 4 * a * c
    if discriminant < 0:
        return []
    elif discriminant == 0:
        return [-b / (2 * a)]
    return [(-b + discriminant ** 0.5) / (2 * a), (-b - discriminant ** 0.5) / (2 * a)]

# Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.


def print_list(items):
    for item in items:
        print(item)

# Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).
# print(reverse_list([1, 2, 3, 4, 5]))
# # [5, 4, 3, 2, 1]
# print(reverse_list(["A", "B", "C"]))
# # ["C", "B", "A"]


def reverse_list(items):
    reversed_items = []
    for item in items:
        reversed_items.insert(0, item)
    return reversed_items

# Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items


def capitalize_list_items(items):
    capitalized_items = []
    for item in items:
        capitalized_items.append(item.capitalize())
    return capitalized_items

# Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.
# food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk'];
# print(add_item(food_stuff, 'Meat'))     # ['Potato', 'Tomato', 'Mango', 'Milk','Meat'];
# numbers = [2, 3, 7, 9];
# print(add_item(numbers, 5))      # [2, 3, 7, 9, 5]


def add_item(items, item):
    items.append(item)
    return items


# Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.
# food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
# print(remove_item(food_stuff, 'Mango'))  # ['Potato', 'Tomato', 'Milk'];
# numbers = [2, 3, 7, 9]
# print(remove_item(numbers, 3))  # [2, 7, 9]
def remove_item(items, item):
    if item in items:
        items.remove(item)
    return items


# Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.
# print(sum_of_numbers(5))  # 15
# print(sum_of_numbers(10)) # 55
# print(sum_of_numbers(100)) # 5050
def sum_of_numbers(number):
    total = 0
    for num in range(1, number + 1):
        total += num
    return total


# Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(number):
    total = 0
    for num in range(1, number + 1, 2):
        total += num
    return total


# Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_even(number):
    total = 0
    for num in range(2, number + 1, 2):
        total += num
    return total
