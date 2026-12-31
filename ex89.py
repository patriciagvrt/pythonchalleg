# Create a program that reads a student's name and two grades.
# It stores them in a list and, when finished, displays a report with the
# average and allows the user to query the grades of a student by number.
students = []

while True:
    name = str(input('Student name: ')).strip()
    first_grade = float(input('First grade: '))
    second_grade = float(input('Second grade: '))
    average = (first_grade + second_grade) / 2
    students.append([name, [first_grade, second_grade], average])

    answer = str(input('Do you want to continue? [Y/N] ')).strip().upper()
    if answer not in ('Y', 'YES'):
        break

print('-' * 40)
print(f'{"No.":<4}{"Name":<20}{"Average":>8}')
print('-' * 40)
for index, student in enumerate(students):
    print(f'{index:<4}{student[0]:<20}{student[2]:>8.1f}')

while True:
    print('-' * 40)
    student_number = int(input('Show grades for which student? (Use 999 to stop): '))
    if student_number == 999:
        break
    if 0 <= student_number < len(students):
        print(
            f"Grades for {students[student_number][0]}: "
            f"{students[student_number][1]}"
        )
    else:
        print('Invalid student number.')
