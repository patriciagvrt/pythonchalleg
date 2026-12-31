# Create a function that keeps asking until the user enters a valid integer.
def read_integer(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print('Invalid input. Please enter an integer.')


number = read_integer('Enter an integer: ')
print(f'You entered {number}.')
