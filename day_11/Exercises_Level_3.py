from day_11 import countries_data

# Write a function called is_prime, which checks if a number is prime.


def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

# Write a functions which checks if all items are unique in the list.


def are_all_unique(lst):
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if lst[i] == lst[j]:
                return False
    return True

# Write a function which checks if all the items of the list are of the same data type.


def are_all_same_type(lst):
    if not lst:
        return True
    first_type = type(lst[0])
    return all(type(item) == first_type for item in lst)

# Write a function which check if provided variable is a valid python variable


def is_valid_variable(var):
    import keyword
    return var.isidentifier() and not keyword.iskeyword(var)

# Go to the data folder and access the countries-data.py file.
# Create a function called the most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order
# Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.


def most_spoken_languages(countries_data, top_n=10):
    from collections import Counter
    language_counter = Counter()
    for country in countries_data:
        languages = country.get('languages', [])
        language_counter.update(languages)
    return language_counter.most_common(top_n)


def most_populated_countries(countries_data, top_n=10):
    sorted_countries = sorted(
        countries_data, key=lambda x: x.get('population', 0), reverse=True)
    return sorted_countries[:top_n]
