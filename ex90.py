# Create a program that reads a student's name and average,
# stores it in a dictionary, and determines whether the student passed.
student = {}
student['name'] = str(input('Student name: ')).strip()
student['average'] = float(input(f"Average for {student['name']}: "))

if student['average'] >= 7:
    student['status'] = 'Passed'
elif student['average'] >= 5:
    student['status'] = 'Recovery'
else:
    student['status'] = 'Failed'

print('-' * 30)
for key, value in student.items():
    print(f'{key.capitalize()}: {value}')
