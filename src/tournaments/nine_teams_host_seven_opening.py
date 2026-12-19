import csv
import random
import math
import geopy.distance as gp
import time

def import_everything(conference):
    global teams, games
    global seed1, seed2, seed3, seed4, seed5, seed6, seed71, seed72, seed8
    global seed1_name, seed2_name, seed3_name, seed4_name, seed5_name, seed6_name, seed71_name, seed72_name, seed8_name
    global seed1_elo, seed2_elo, seed3_elo, seed4_elo, seed5_elo, seed6_elo, seed71_elo, seed72_elo, seed8_elo

    teams = []
    with open("../../outputs/teams_output.csv", 'r') as data:
        for line in csv.DictReader(data):
            teams.append(line)
    for i in range(len(teams)):
        teams[i]['elo'] = float(teams[i]['elo'])

    games = []
    with open(f"../../inputs/Tournaments/Tournaments - {conference}.csv", 'r') as data:
        for line in csv.DictReader(data):
            games.append(line)

    # 9 teams, Opening Round at one location, rest of matches at one location
    # teams by seeds
    seed1 = games[3]['t1']
    seed2 = games[2]['t1']
    seed3 = games[1]['t1']
    seed4 = games[4]['t1']
    seed5 = games[4]['t2']
    seed6 = games[1]['t2']
    seed71 = games[0]['t1']
    seed72 = games[0]['t2']
    seed8 = games[3]['t2']

    # long team name and VBelo rating for graphic
    for i in range(len(teams)):
        if teams[i]['short_name'] == seed1:
            seed1_name = teams[i]['full_name']
            seed1_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed2:
            seed2_name = teams[i]['full_name']
            seed2_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed3:
            seed3_name = teams[i]['full_name']
            seed3_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed4:
            seed4_name = teams[i]['full_name']
            seed4_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed5:
            seed5_name = teams[i]['full_name']
            seed5_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed6:
            seed6_name = teams[i]['full_name']
            seed6_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed71:
            seed71_name = teams[i]['full_name']
            seed71_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed72:
            seed72_name = teams[i]['full_name']
            seed72_elo = teams[i]['elo']
        if teams[i]['short_name'] == seed8:
            seed8_name = teams[i]['full_name']
            seed8_elo = teams[i]['elo']

    global seed1_win, seed2_win, seed3_win, seed4_win, seed5_win, seed6_win, seed71_win, seed72_win, seed8_win
    global seed1_finals, seed2_finals, seed3_finals, seed4_finals, seed5_finals, seed6_finals, seed71_finals, seed72_finals, seed8_finals
    global seed1_semis, seed2_semis, seed3_semis, seed4_semis, seed5_semis, seed6_semis, seed71_semis, seed72_semis, seed8_semis
    global seed71_quart, seed72_quart

# winning
seed1_win, seed2_win, seed3_win, seed4_win, seed5_win, seed6_win, seed71_win, seed72_win, seed8_win = 0, 0, 0, 0, 0, 0, 0, 0, 0

# making finals
seed1_finals, seed2_finals, seed3_finals, seed4_finals, seed5_finals, seed6_finals, seed71_finals, seed72_finals, seed8_finals = 0, 0, 0, 0, 0, 0, 0, 0, 0

# making the semis
seed1_semis, seed2_semis, seed3_semis, seed4_semis, seed5_semis, seed6_semis, seed71_semis, seed72_semis, seed8_semis = 0, 0, 0, 0, 0, 0, 0, 0, 0

# making the quarterfinals
seed71_quart, seed72_quart = 0, 0


def probability(rating1, rating2):
    return 1.0 * 1.0 / (1 + 1.0 * math.pow(10, 1.0 * (rating1 - rating2) / 400))


def elorating(game, K, t):
    global seed1_win, seed2_win, seed3_win, seed4_win, seed5_win, seed6_win, seed71_win, seed72_win, seed8_win
    global seed1_finals, seed2_finals, seed3_finals, seed4_finals, seed5_finals, seed6_finals, seed71_finals, seed72_finals, seed8_finals
    global seed1_semis, seed2_semis, seed3_semis, seed4_semis, seed5_semis, seed6_semis, seed71_semis, seed72_semis, seed8_semis
    global seed71_quart, seed72_quart

    global r1_start, r2_start, r1_adjust, r2_adjust, r1_end, r2_end
    for i in range(len(teams)):
        if game['t1'] == teams[i]['short_name']:
            r1_start = teams[i]['elo']
            game['elo_start_team1'] = r1_start
    for i in range(len(teams)):
        if game['t2'] == teams[i]['short_name']:
            r2_start = teams[i]['elo']
            game['elo_start_team2'] = r2_start

# sets adjusted elo in case there is no adjusted needed
# will probably be removed when travel is added
    game['elo_adjusted_team1'] = r1_start
    game['elo_adjusted_team2'] = r2_start
    r1_adjust = r1_start
    r2_adjust = r2_start

# home court advantage
    if game['home'] == game['t2']:
        r2_adjust = r2_start + 50
        game['elo_adjusted_team2'] = r2_adjust
    elif game['home'] == game['t1']:
        r1_adjust = r1_start + 50
        game['elo_adjusted_team1'] = r2_adjust

# Travel adjustment
# Minus t elo for every 500 miles traveled, limit of -25 eloRating
    global loc_home, loc_1, loc_2
    for i in range(len(teams)):
        if game['home'] == teams[i]['short_name']:
            loc_home = teams[i]['location']
        if game['t1'] == teams[i]['short_name']:
            loc_1 = teams[i]['location']
        if game['t2'] == teams[i]['short_name']:
            loc_2 = teams[i]['location']
    dist_1 = gp.distance(loc_home,loc_1).miles
    dist_2 = gp.distance(loc_home,loc_2).miles
    score1 = math.floor(dist_1/250) * t
    score2 = math.floor(dist_2/250) * t
    if score1 < -25:
        score1 = -25
    if score2 < -25:
        score2 = -25
    r1_adjust = r1_adjust + score1
    r2_adjust = r2_adjust + score2
    game['elo_adjusted_team1'] = r1_adjust
    game['elo_adjusted_team2'] = r2_adjust

# Calculate probabilities
    p1 = probability(r2_adjust, r1_adjust)
    game['probability_team1'] = p1
    p2 = probability(r1_adjust, r2_adjust)
    game['probability_team2'] = p2

# Monte Carlo part
    random_outcome = random.random()

# Match 1: 71 vs 72 (opening round)
    """if game['date'] == '1' and random_outcome < p1:
        games[2]['t2'] = game['t1']
        seed71_quart += 1
    elif game['date'] == '1' and random_outcome > p1:
        games[2]['t2'] = game['t2']
        seed72_quart += 1

# Match 2: 3 vs 6 (quarters)
    if game['date'] == '2' and random_outcome < p1:
        games[6]['t1'] = game['t1']
        seed3_semis += 1
    elif game['date'] == '2' and random_outcome > p1:
        games[6]['t1'] = game['t2']
        seed6_semis += 1

# Match 3: 2 vs 71/72 (quarters)
    if game['date'] == '3' and random_outcome < p1:
        games[6]['t2'] = game['t1']
        seed2_semis += 1
    elif game['date'] == '3' and random_outcome > p1:
        games[6]['t2'] = game['t2']
        if game['t2'] == seed71:
            seed71_semis += 1
        elif game['t2'] == seed72:
            seed72_semis += 1

# Match 4: 1 vs 8 (quarters)
    if game['date'] == '4' and random_outcome < p1:
        games[5]['t1'] = game['t1']
        seed1_semis += 1
    elif game['date'] == '4' and random_outcome > p1:
        games[5]['t1'] = game['t2']
        seed8_semis += 1

# Match 5: 4 vs 5 (quarters)
    if game['date'] == '5' and random_outcome < p1:
        games[5]['t2'] = game['t1']
        seed4_semis += 1
    elif game['date'] == '5' and random_outcome > p1:
        games[5]['t2'] = game['t2']
        seed5_semis += 1"""

# Match 6: 1/8 vs 4/5 (semis)
    if game['date'] == '6' and random_outcome < p1:
        games[7]['t1'] = game['t1']
        if game['t1'] == seed1:
            seed1_finals += 1
        elif game['t1'] == seed8:
            seed8_finals += 1
    elif game['date'] == '6' and random_outcome > p1:
        games[7]['t1'] = game['t2']
        if game['t2'] == seed4:
            seed4_finals += 1
        elif game['t2'] == seed5:
            seed5_finals += 1

# Match 7: 3/6 vs 2/71/72 (semis)
    if game['date'] == '7' and random_outcome < p1:
        games[7]['t2'] = game['t1']
        if game['t1'] == seed3:
            seed3_finals += 1
        elif game['t1'] == seed6:
            seed6_finals += 1
    elif game['date'] == '7' and random_outcome > p1:
        games[7]['t2'] = game['t2']
        if game['t2'] == seed2:
            seed2_finals += 1
        elif game['t2'] == seed71:
            seed71_finals += 1
        elif game['t2'] == seed72:
            seed72_finals += 1

# Match 8: 1/4/5/8 vs 2/3/6/71/72 (finals)
    if game['date'] == '8' and random_outcome < p1:
        if game['t1'] == seed1:
            seed1_win += 1
        elif game['t1'] == seed4:
            seed4_win += 1
        elif game['t1'] == seed5:
            seed5_win += 1
        elif game['t1'] == seed8:
            seed8_win += 1
    elif game['date'] == '8' and random_outcome > p1:
        if game['t2'] == seed2:
            seed2_win += 1
        elif game['t2'] == seed3:
            seed3_win += 1
        elif game['t2'] == seed6:
            seed6_win += 1
        elif game['t2'] == seed71:
            seed71_win += 1
        elif game['t2'] == seed72:
            seed72_win += 1


def post_season(K, t):
    for i in range(len(games)):
        elorating(games[i], K, t)


def nine_teams_host_seven_opening(sims,conference):
    start_time = time.time()
    import_everything(conference)
    for i in range(sims):
        post_season(60, -5)

# formatting for printing (the hard way)
    seed1_win_p = "{:.2%}".format(seed1_win/sims)
    seed2_win_p = "{:.2%}".format(seed2_win/sims)
    seed3_win_p = "{:.2%}".format(seed3_win/sims)
    seed4_win_p = "{:.2%}".format(seed4_win/sims)
    seed5_win_p = "{:.2%}".format(seed5_win/sims)
    seed6_win_p = "{:.2%}".format(seed6_win/sims)
    seed71_win_p = "{:.2%}".format(seed71_win/sims)
    seed72_win_p = "{:.2%}".format(seed72_win/sims)
    seed8_win_p = "{:.2%}".format(seed8_win/sims)

    seed1_finals_p = "{:.2%}".format(seed1_finals/sims)
    seed2_finals_p = "{:.2%}".format(seed2_finals/sims)
    seed3_finals_p = "{:.2%}".format(seed3_finals/sims)
    seed4_finals_p = "{:.2%}".format(seed4_finals/sims)
    seed5_finals_p = "{:.2%}".format(seed5_finals/sims)
    seed6_finals_p = "{:.2%}".format(seed6_finals/sims)
    seed71_finals_p = "{:.2%}".format(seed71_finals/sims)
    seed72_finals_p = "{:.2%}".format(seed72_finals/sims)
    seed8_finals_p = "{:.2%}".format(seed8_finals/sims)

    seed1_semis_p = "{:.2%}".format(seed1_semis/sims)
    seed2_semis_p = "{:.2%}".format(seed2_semis/sims)
    seed3_semis_p = "{:.2%}".format(seed3_semis/sims)
    seed4_semis_p = "{:.2%}".format(seed4_semis/sims)
    seed5_semis_p = "{:.2%}".format(seed5_semis/sims)
    seed6_semis_p = "{:.2%}".format(seed6_semis/sims)
    seed71_semis_p = "{:.2%}".format(seed71_semis/sims)
    seed72_semis_p = "{:.2%}".format(seed72_semis/sims)
    seed8_semis_p = "{:.2%}".format(seed8_semis/sims)

    seed71_quart_p = "{:.2%}".format(seed71_quart/sims)
    seed72_quart_p = "{:.2%}".format(seed72_quart/sims)

    print("Seed,,Team,VBelo Rating,Reach Quarters,Reach Semis,Reach Finals,Champions")
    print(f"1,![Long Beach Logo](https://upload.wikimedia.org/wikipedia/commons/thumb/2/29/Long_Beach_State_Athletics_logo.svg/800px-Long_Beach_State_Athletics_logo.svg.png),{seed1_name},{seed1_elo},100%,{seed1_semis_p},{seed1_finals_p},{seed1_win_p}")
    print(f"2,![Hawaii Logo](https://upload.wikimedia.org/wikipedia/commons/thumb/d/de/Hawaii_Warriors_logo.svg/1280px-Hawaii_Warriors_logo.svg.png),{seed2_name},{seed2_elo},100%,{seed2_semis_p},{seed2_finals_p},{seed2_win_p}")
    print(f"3,![UCLA Logo](https://upload.wikimedia.org/wikipedia/commons/thumb/d/d1/UCLA_Bruins_primary_logo.svg/1920px-UCLA_Bruins_primary_logo.svg.png),{seed3_name},{seed3_elo},100%,{seed3_semis_p},{seed3_finals_p},{seed3_win_p}")
    print(f"4,![Loyola Logo](https://upload.wikimedia.org/wikipedia/en/thumb/6/69/Loyola_Ramblers_logo.svg/1280px-Loyola_Ramblers_logo.svg.png),{seed4_name},{seed4_elo},100%,{seed4_semis_p},{seed4_finals_p},{seed4_win_p}")
    print(f"5,![Pepperdine Logo](https://upload.wikimedia.org/wikipedia/commons/thumb/f/f2/Pepperdine_Waves_logo.svg/800px-Pepperdine_Waves_logo.svg.png),{seed5_name},{seed5_elo},100%,{seed5_semis_p},{seed5_finals_p},{seed5_win_p}")
    print(f"6,![Belmont Abbey Logo](https://www.ncaa.com/sites/default/files/images/logos/schools/bgd/belmont-abbey.svg),{seed6_name},{seed6_elo},100%,{seed6_semis_p},{seed6_finals_p},{seed6_win_p}")
    print(f"7,![Penn State Logo](https://upload.wikimedia.org/wikipedia/en/thumb/3/3a/Penn_State_Nittany_Lions_logo.svg/1280px-Penn_State_Nittany_Lions_logo.svg.png),{seed71_name},{seed71_elo},{seed71_quart_p},{seed71_semis_p},{seed71_finals_p},{seed71_win_p}")
    print(f"7,![Daemen Logo](https://upload.wikimedia.org/wikipedia/en/thumb/8/88/Daemen_Wildcats_logo.svg/1280px-Daemen_Wildcats_logo.svg.png),{seed72_name},{seed72_elo},{seed72_quart_p},{seed72_semis_p},{seed72_finals_p},{seed72_win_p}")
    print(f"8,![Fort Valley State Logo](https://upload.wikimedia.org/wikipedia/en/thumb/e/ed/Fort_Valley_State_Wildcats_logo.svg/1024px-Fort_Valley_State_Wildcats_logo.svg.png),{seed8_name},{seed8_elo},100%,{seed8_semis_p},{seed8_finals_p},{seed8_win_p}")

    print("\n\n--- %s seconds ---" % (time.time() - start_time))


nine_teams_host_seven_opening(100000,"National")
