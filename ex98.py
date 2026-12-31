# Create a function that counts from a starting number to an ending number.
# The step is adjusted to count in the right direction.
def counter(start, end, step):
    if step == 0:
        raise ValueError('The step cannot be zero.')

    step = abs(step) if end >= start else -abs(step)
    stop = end + (1 if step > 0 else -1)
    for number in range(start, stop, step):
        print(number, end=' ')
    print('Finished!')


first = int(input('Start: '))
last = int(input('End: '))
interval = int(input('Step: '))
counter(first, last, interval)
