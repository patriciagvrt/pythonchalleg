# Create a function that displays a message inside a box.
def write_message(message):
    line = '-' * (len(message) + 4)
    print(line)
    print(f'  {message}')
    print(line)


text = str(input('Enter a message: ')).strip()
write_message(text)
