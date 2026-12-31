# Create a function that receives any number of integers and displays
# the largest value and how many values were entered.
def largest(*numbers):
    if not numbers:
        print('No values were entered.')
        return None

    maximum = max(numbers)
    print(f'Values: {numbers}')
    print(f'Total values: {len(numbers)}')
    print(f'Largest value: {maximum}')
    return maximum


values = []
while True:
    values.append(int(input('Enter an integer: ')))
    answer = str(input('Add another value? [Y/N] ')).strip().upper()
    if answer not in ('Y', 'YES'):
        break

largest(*values)
