# Draw five random numbers, then display their sum of even values.
from random import randint


def draw_numbers():
    numbers = [randint(1, 10) for _ in range(5)]
    print(f'Numbers drawn: {numbers}')
    return numbers


def sum_even(numbers):
    total = sum(number for number in numbers if number % 2 == 0)
    print(f'Sum of even numbers: {total}')
    return total


drawn_numbers = draw_numbers()
sum_even(drawn_numbers)
