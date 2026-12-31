# Create a program that reads name, sex, and age for several people.
# Store the data in a dictionary and all dictionaries in a list.
# At the end, show the total people, average age, and optional groups.
people = []
women = []
above_average = []

while True:
    person = {}
    person['name'] = str(input('Name: ')).strip()

    while True:
        person['sex'] = str(input('Sex [M/F]: ')).strip().upper()
        if person['sex'] in ('M', 'F'):
            break
        print('Invalid sex. Use M or F.')

    person['age'] = int(input('Age: '))
    people.append(person)

    answer = str(input('Do you want to continue? [Y/N] ')).strip().upper()
    if answer not in ('Y', 'YES'):
        break

average_age = sum(person['age'] for person in people) / len(people)

for person in people:
    if person['sex'] == 'F':
        women.append(person['name'])
    if person['age'] > average_age:
        above_average.append(person['name'])

print('-' * 40)
print(f'A) Total people registered: {len(people)}')
print(f'B) Average age: {average_age:.2f} years')
print(f'C) Women: {", ".join(women) if women else "none"}')
print(f'D) People above average age: '
      f'{", ".join(above_average) if above_average else "none"}')
