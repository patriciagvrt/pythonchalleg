# Create a program that manages a football player's performance.
# It reads the name, number of matches, and goals in each match.
player = {}
player['name'] = str(input("Player's name: ")).strip()
number_of_matches = int(input(f'How many matches did {player["name"]} play? '))

goals = []
for match in range(1, number_of_matches + 1):
    goals.append(int(input(f'Goals in match {match}: ')))

player['goals'] = goals
player['total'] = sum(goals)

print('-' * 50)
print(player)
print('-' * 50)
print(f"The player {player['name']} played {number_of_matches} matches.")
for match, goal_count in enumerate(goals, start=1):
    print(f'   => In match {match}, he scored {goal_count} goals.')
print(f"A total of {player['total']} goals.")
