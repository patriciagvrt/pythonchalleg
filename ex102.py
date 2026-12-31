# Create a function that calculates the factorial of a non-negative integer.
def factorial(number):
    if number < 0:
        raise ValueError('Factorial is only defined for non-negative integers.')

    result = 1
    for value in range(2, number + 1):
        result *= value
    return result


number = int(input('Enter a non-negative integer: '))
print(f'{number}! = {factorial(number)}')
