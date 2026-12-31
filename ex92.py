# Create a program that reads a person's name, year of birth, and work permit number.
# It calculates age and how many years remain until retirement.
# People younger than 18 have no work permit number requirement.
from datetime import date

person = {}
person['name'] = str(input('Name: ')).strip()
birth_year = int(input('Birth year: '))
person['age'] = date.today().year - birth_year

if person['age'] >= 18:
    person['work permit'] = int(input('Work permit number (0 if none): '))
    if person['work permit'] != 0:
        hire_year = int(input('Year hired: '))
        retirement_age = int(input('Retirement age (use 65 if unknown): '))
        person['retirement year'] = hire_year + retirement_age
        person['years to retirement'] = max(
            0,
            person['retirement year'] - date.today().year,
        )
    else:
        person['retirement year'] = None
        person['years to retirement'] = None

print('-' * 30)
for key, value in person.items():
    print(f'{key.capitalize()}: {value}')
