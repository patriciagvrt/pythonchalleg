# Create a function that gathers a player's match results and reports
# their total goals and average goals per match.
def analyze_player(name, goals_per_match):
    total_goals = sum(goals_per_match)
    match_count = len(goals_per_match)
    average = total_goals / match_count if match_count else 0

    print(f'Player: {name}')
    print(f'Matches: {match_count}')
    print(f'Goals per match: {goals_per_match}')
    print(f'Total goals: {total_goals}')
    print(f'Average goals per match: {average:.2f}')


player_name = str(input("Player's name: ")).strip()
match_count = int(input('Number of matches: '))

goals = []
for match in range(1, match_count + 1):
    goals.append(int(input(f'Goals in match {match}: ')))

analyze_player(player_name, goals)
