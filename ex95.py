# Enhance the football player challenge to support multiple players.
# It stores all player records in a list and allows the user to view match details.
players = []

while True:
    player = {}
    player['name'] = str(input("Player's name: ")).strip()
    number_of_matches = int(input(f'How many matches did {player["name"]} play? '))

    goals = []
    for match in range(1, number_of_matches + 1):
        goals.append(int(input(f'Goals in match {match}: ')))

    player['goals'] = goals
    player['total'] = sum(goals)
    players.append(player)

    answer = str(input('Do you want to add another player? [Y/N] ')).strip().upper()
    if answer not in ('Y', 'YES'):
        break

print('-' * 50)
print(f'{"No.":<4}{"Name":<20}{"Goals":<20}{"Total":>5}')
print('-' * 50)
for index, player in enumerate(players):
    print(
        f'{index:<4}{player["name"]:<20}'
        f'{str(player["goals"]):<20}{player["total"]:>5}'
    )

while True:
    print('-' * 50)
    player_number = int(input('Show details for which player? (999 to stop): '))
    if player_number == 999:
        break
    if 0 <= player_number < len(players):
        player = players[player_number]
        print(f'-- Match details for {player["name"]}:')
        for match, goal_count in enumerate(player['goals'], start=1):
            print(f'   Match {match}: {goal_count} goals')
    else:
        print('Invalid player number.')
