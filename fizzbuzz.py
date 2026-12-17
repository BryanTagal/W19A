import random


def fizz_buzz(number):
    # Check "both" first so a number like 15 only prints FizzBuzz, not Fizz too
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)


# A list of 20 random numbers between 1 and 100
random_numbers = []
for i in range(20):
    random_numbers.append(random.randint(1, 100))

print("Numbers:", random_numbers)

# Run the function once for each number in the list
for number in random_numbers:
    fizz_buzz(number)
