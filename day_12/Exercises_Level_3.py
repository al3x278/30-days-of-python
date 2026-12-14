# Call your function shuffle_list, it takes a list as a parameter and it returns a shuffled list
import random


def shuffle_list(lst):
    shuffled = lst[:]
    random.shuffle(shuffled)
    return shuffled

# Write a function which returns an array of seven random numbers in a range of 0-9. All the numbers must be unique.


def seven_unique_random_numbers():
    numbers = list(range(10))
    random.shuffle(numbers)
    return numbers[:7]
