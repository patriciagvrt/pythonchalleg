# Create a function that displays a player's name and goal count.
# Use defaults when no information is provided.
def player_card(name='<unknown>', goals=0):
    print(f'Player {name} scored {goals} goal(s) this season.')


player_name = str(input("Player's name: ")).strip()
goal_input = str(input('Goals scored: ')).strip()

if not player_name:
    player_name = '<unknown>'
if not goal_input:
    player_card(player_name)
else:
    player_card(player_name, int(goal_input))
