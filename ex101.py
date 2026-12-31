# Create a function that determines a person's voting status from their
# birth year: mandatory, optional, or not yet eligible.
from datetime import date


def voting_status(birth_year):
    age = date.today().year - birth_year

    if age < 16:
        status = 'Not eligible to vote'
    elif age < 18 or age >= 65:
        status = 'Optional vote'
    else:
        status = 'Mandatory vote'

    return age, status


year_of_birth = int(input('Year of birth: '))
age, status = voting_status(year_of_birth)
print(f'Age: {age}')
print(f'Status: {status}')
