# Create a program that reads a 4x4 matrix and, at the end, shows:
# a) the sum of all even numbers,
# b) the sum of the values in the third column,
# c) the highest value in the second row.
matrix = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
sum_even = sum_third_column = 0

for row in range(4):
    for column in range(4):
        number = int(input(f'Enter a value for row {row + 1}, column {column + 1}: '))
        matrix[row][column] = number

        if number % 2 == 0:
            sum_even += number
        if column == 2:
            sum_third_column += number

print('The entered matrix:')
for row in matrix:
    print(' '.join(f'[{number:^5}]' for number in row))

print(f'The sum of all even values is {sum_even}.')
print(f'The sum of the third column is {sum_third_column}.')
print(f'The highest value in the second row is {max(matrix[1])}.')
