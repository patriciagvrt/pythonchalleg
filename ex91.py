# Create a program that asks how many dice will be rolled,
# generates the results using random numbers, and stores them in a dictionary.
# Finally, show the values in descending order of frequency.
from random import randint
from time import sleep
from collections import Counter

number_of_dice = int(input('How many dice do you want to roll? '))
results = {}

for index in range(1, number_of_dice + 1):
    result = randint(1, 6)
    results[f'Dice {index}'] = result
    print(f'Dice {index} = {result}')
    sleep(0.3)

print('-' * 30)
print('Ranking:')
frequency = Counter(results.values())
ranking = sorted(frequency.items(), key=lambda item: item[1], reverse=True)
for position, (value, count) in enumerate(ranking, start=1):
    print(f'{position} place: value {value}, frequency {count}')
