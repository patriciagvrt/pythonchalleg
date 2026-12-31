# Create a function that generates and displays multiple sorted random bets.
# The program asks how many bets to create and, by default, generates 6 unique
# numbers between 1 and 60 for each bet.
from random import randint


def generate_bet(amount=6):
    bet = []
    while len(bet) < amount:
        number = randint(1, 60)
        if number not in bet:
            bet.append(number)
    bet.sort()
    return bet


print('BET GENERATOR')
number_of_bets = int(input('How many bets do you want to generate? '))

for current in range(1, number_of_bets + 1):
    bet = generate_bet()
    print(f'Bet {current}: {bet}')
