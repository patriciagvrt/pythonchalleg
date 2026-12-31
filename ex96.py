# Create a function named area() that receives the width and length of a property
# and calculates the area. Also display a formatted report.
def area(width, length):
    total = width * length
    print(f'The area of a {width:.1f} x {length:.1f} property is '
          f'{total:.1f} m2.')
    return total


print('PROPERTY CONTROL')
print('-' * 30)
property_width = float(input('Property width (m): '))
property_length = float(input('Property length (m): '))
area(property_width, property_length)
