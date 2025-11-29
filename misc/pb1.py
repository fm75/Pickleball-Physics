from random import random


def win_point(serve_percent_rate = 0.44):
    return 1 if random() <= serve_percent_rate else 0


def game_over(tp1, tp2, game_to = 11, win_by=2):
    if tp1 < game_to and tp2 < game_to: return False
    if tp1 >= tp2 + win_by:             return True
    if tp2 >= tp1 + win_by:             return True
    return False


def simulate_doubles_game(win_rate=[[0.415, 0.415], [0.415, 0.415]],
                        game_to=11, win_by=2, debug=False):
    # Simulate a game. If debug, Report each rally and the final score
    
    points = [0,0]
    rallies = 0
    serving_team = 0
    serving_server = 1

    while not game_over(points[0], points[1]):
        rallies += 1
        if (debug):
            print(serving_team, serving_server, points)
        if win_point(win_rate[serving_team][serving_server]):
            points[serving_team] += 1
            continue
        if serving_server == 1:
            serving_team = (serving_team + 1) % 2
            serving_server = 0
            continue
        serving_server += 1
    if debug:
        print()
        print(serving_team, serving_server, points)

    return (serving_team, serving_server, points, rallies)
1
