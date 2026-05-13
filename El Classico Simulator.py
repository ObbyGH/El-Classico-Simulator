# El Classico Live Simulator

import random
import time

teams_and_squads = {
    "Barcelona": { 
        "player1":  {"name": "Lewandowski",     "goalScoringAbility": 18, "assistingAbility":  5, "position": "ST"},
        "player2":  {"name": "Ferran",          "goalScoringAbility": 14, "assistingAbility":  8, "position": "ST"},
        "player3":  {"name": "Lamine Yamal",    "goalScoringAbility": 15, "assistingAbility": 17, "position": "RW"},
        "player4":  {"name": "Roony Bardghji",  "goalScoringAbility":  7, "assistingAbility":  8, "position": "RW"},
        "player5":  {"name": "Raphinha",        "goalScoringAbility": 16, "assistingAbility": 14, "position": "LW"},
        "player6":  {"name": "Rashford",        "goalScoringAbility": 13, "assistingAbility": 11, "position": "LW"},
        
        "player7":  {"name": "Olmo",            "goalScoringAbility": 11, "assistingAbility": 10, "position": "CAM"},
        "player8":  {"name": "Fermin",          "goalScoringAbility": 13, "assistingAbility":  8, "position": "CAM"},        
        "player9":  {"name": "Pedri",           "goalScoringAbility":  6, "assistingAbility": 12, "position": "CM"},
        "player10": {"name": "Gavi",            "goalScoringAbility":  7, "assistingAbility":  6, "position": "CM"},
        "player11": {"name": "Frenkie De Jong", "goalScoringAbility":  3, "assistingAbility":  5, "position": "CDM"},
        "player12": {"name": "Marc Casado",     "goalScoringAbility":  2, "assistingAbility":  7, "position": "CDM"},
        "player13": {"name": "Marc Bernal",     "goalScoringAbility":  1, "assistingAbility":  4, "position": "CDM"},
        
        "player14": {"name": "Kounde",          "goalScoringAbility":  6, "assistingAbility":  7, "position": "RB"},
        "player15": {"name": "Eric Garcia",     "goalScoringAbility":  6, "assistingAbility":  7, "position": "RB"},
        "player16": {"name": "Hector Fort",     "goalScoringAbility":  3, "assistingAbility":  4, "position": "RB"},
        "player17": {"name": "Balde",           "goalScoringAbility":  4, "assistingAbility":  8, "position": "LB"},
        "player18": {"name": "Gerard Martin",   "goalScoringAbility":  3, "assistingAbility":  5, "position": "LB"},
        "player19": {"name": "Jofre Torrents",  "goalScoringAbility":  1, "assistingAbility":  6, "position": "LB"},
        "player20": {"name": "Inigo Martinez",  "goalScoringAbility":  5, "assistingAbility":  5, "position": "CB"},
        "player21": {"name": "Cubarsi",         "goalScoringAbility":  2, "assistingAbility":  5, "position": "CB"},
        "player22": {"name": "Araujo",          "goalScoringAbility":  4, "assistingAbility":  3, "position": "CB"},
        "player23": {"name": "Christensen",     "goalScoringAbility":  5, "assistingAbility":  2, "position": "CB"},
    },
    "Real Madrid": {
        "player1":  {"name": "Mbappe",          "goalScoringAbility": 17, "assistingAbility":  6, "position": "ST"},
        "player2":  {"name": "Endrick",         "goalScoringAbility": 10, "assistingAbility":  3, "position": "ST"},
        "player3":  {"name": "Gonzalo Garcia",  "goalScoringAbility":  9, "assistingAbility":  3, "position": "ST"},
        "player4":  {"name": "Vini",            "goalScoringAbility": 13, "assistingAbility": 12, "position": "LW"},
        "player5":  {"name": "Rodrygo",         "goalScoringAbility": 10, "assistingAbility": 10, "position": "RW"},
        "player6":  {"name": "Brahim Diaz",     "goalScoringAbility":  9, "assistingAbility":  7, "position": "RW"},
        
        "player7":  {"name": "Bellingham",      "goalScoringAbility": 13, "assistingAbility":  9, "position": "CAM"},
        "player8":  {"name": "Arda Guler",      "goalScoringAbility":  8, "assistingAbility":  7, "position": "CAM"},
        "player9":  {"name": "Valverde",        "goalScoringAbility":  9, "assistingAbility":  5, "position": "CM"},
        "player10": {"name": "Ceballos",        "goalScoringAbility":  2, "assistingAbility":  4, "position": "CM"},
        "player11": {"name": "Camavinga",       "goalScoringAbility":  3, "assistingAbility":  3, "position": "CDM"},
        "player12": {"name": "Tchouameni",      "goalScoringAbility":  7, "assistingAbility":  3, "position": "CDM"},
        
        "player13": {"name": "Trent",           "goalScoringAbility":  8, "assistingAbility": 10, "position": "RB"},
        "player14": {"name": "Carvajal",        "goalScoringAbility":  5, "assistingAbility":  7, "position": "RB"},
        "player15": {"name": "Alvaro Carreras", "goalScoringAbility":  5, "assistingAbility":  5, "position": "LB"},
        "player16": {"name": "Ferland Mendy",   "goalScoringAbility":  2, "assistingAbility":  2, "position": "LB"},
        "player17": {"name": "Fran Garcia",     "goalScoringAbility":  4, "assistingAbility":  4, "position": "LB"},
        "player18": {"name": "Huijsen",         "goalScoringAbility":  3, "assistingAbility":  6, "position": "CB"}, 
        "player19": {"name": "Rudiger",         "goalScoringAbility":  5, "assistingAbility":  3, "position": "CB"},
        "player20": {"name": "Eder Militao",    "goalScoringAbility":  5, "assistingAbility":  2, "position": "CB"},
        "player21": {"name": "David Alaba",     "goalScoringAbility":  2, "assistingAbility":  3, "position": "CB"},
        "player22": {"name": "Raul Asencio",    "goalScoringAbility":  1, "assistingAbility":  4, "position": "CB"},       
    }
}
current_XI = {
    "Barcelona": {
        "ST": teams_and_squads["Barcelona"]["player1"],
        "RW": teams_and_squads["Barcelona"]["player3"],
        "LW": teams_and_squads["Barcelona"]["player5"],
        "CAM": teams_and_squads["Barcelona"]["player7"],
        "CM": teams_and_squads["Barcelona"]["player9"],
        "CDM": teams_and_squads["Barcelona"]["player11"],
        "RB": teams_and_squads["Barcelona"]["player14"],
        "LB": teams_and_squads["Barcelona"]["player17"],
        "CB1": teams_and_squads["Barcelona"]["player20"],
        "CB2": teams_and_squads["Barcelona"]["player21"]
    },
    "Real Madrid": {
        "ST": teams_and_squads["Real Madrid"]["player1"],
        "LW": teams_and_squads["Real Madrid"]["player4"],
        "RW": teams_and_squads["Real Madrid"]["player5"],
        "CAM": teams_and_squads["Real Madrid"]["player7"],
        "CM": teams_and_squads["Real Madrid"]["player9"],
        "CDM": teams_and_squads["Real Madrid"]["player12"],
        "RB": teams_and_squads["Real Madrid"]["player13"],
        "LB": teams_and_squads["Real Madrid"]["player15"],
        "CB1": teams_and_squads["Real Madrid"]["player19"],
        "CB2": teams_and_squads["Real Madrid"]["player18"]
    }
}
current_stats = {
    "Goals": {
        "Barcelona": 0,
        "Real Madrid": 0
    },
}
events = {}
subbed_off = {"Barcelona": set(),
            "Real Madrid": set()}

def simulate_match():
    """
    Starts the simulation and simulates minute by minute.

    Substitutions occur at minute 60, 80, and 90.
    Gives halftime and fulltime recaps.
    """
    added_time = random.randint(1, 6)  # Random added time between 1 and 5 minutes   
    for minute in range(1, 46 + added_time): # First half starts
        generate_goal(minute)
        time.sleep(0.4)
    input("Halftime! Press Enter for the first half recap... ") # Halftime
    goal_recap()
    input("Press Enter to continue to the second half... ")
    added_time = random.randint(3, 9)  # Random added time between 1 and 5 minutes 
    for minute in range(46, 91 + added_time): # Second half starts
        if minute == 60:
            print("60 minutes played, both teams are looking to make a tactical change.")
            substitutions()
        elif minute == 80:
            print("80 minutes played, both teams are looking to make a tactical change.")
            substitutions()
        elif minute == 90:
            print("90 minutes played, both teams are looking to make a tactical change.")
            substitutions()
        generate_goal(minute)
        time.sleep(0.4)
    print(f"\nFinal Score: {current_stats['Goals']['Barcelona']} - {current_stats['Goals']['Real Madrid']}") # Fulltime
    input("Fulltime! Press Enter for the full match recap... ")
    goal_recap()
    man_of_the_match()
    return

def goal_recap():
    """
    Displays a recap of all goals scored during the match at that point in the simulation.
    
    Includes: the minute, team, goal scorer, and assist provider (for all goals).
    """
    for minute in events:
        for i in range(len(events[minute]["team"])):
            team = events[minute]["team"][i]
            scorer = events[minute]["goal_scorer"][i]
            assister = events[minute]["assist_scorer"][i]
            if "(Penalty Missed)" in team:
                print(f"{minute}:\t{team.replace("(Penalty Missed)", "")} - {scorer} (Penalty Missed)")
            elif "(P)" in scorer or assister == "None":
                print(f"{minute}:\t{team} - {scorer}")
            else:
                print(f"{minute}:\t{team} - {scorer} (Assist: {assister})")

def substitutions():
    """
    Substitutes a player from each team at random, for players in the same position.

    Only one player from each team is substituted per function call.
    """
    for team in current_XI:
        positions = list(current_XI[team].keys())
        random.shuffle(positions)
        for pos in positions:
            current_player = current_XI[team][pos]
            # Find all eligible substitutes for this position
            eligible_subs = [
                player for player in teams_and_squads[team].values()
                if player["position"] == current_player["position"]
                and player["name"] not in [p["name"] for p in current_XI[team].values()]
                and player["name"] not in subbed_off[team]
            ]
            if eligible_subs:
                sub_in = random.choice(eligible_subs)
                sub_out = current_player
                subbed_off[team].add(sub_out["name"])
                current_XI[team][pos] = sub_in
                print(f"{team} substitution: {sub_out['name']} (OFF) ---> {sub_in['name']} (ON) ({pos})")
                break
        else:
            print(f"{team} has no available substitutions left!")
    input("Press Enter to continue... ")
    return

def generate_goal(minute: int):
    """
    Generates a random number to determine if a goal is scored in a given minute, for both teams.

    Odds of a goal being scored in any given minute are 7.3% (11/150).
    If a goal is scored, the odds of it being scored by Barcelona are 6/11, and the odds of it being scored by Real Madrid are 5/11.
    
    @param minute: the current minute of the match being simulated.
    """
    goal_chance = random.randint(1, 150)
    if goal_chance > 11:  # 7.3% chance of a goal
        print(f"{minute}:\t{current_stats["Goals"]["Barcelona"]} - {current_stats["Goals"]["Real Madrid"]} ...")
        return
    if goal_chance > 5: # Barcelona score (6/11 odds)
        if goal_chance == 11:
            penalty("Barcelona", minute)
        else:
            normal_goal("Barcelona", minute)
    else: # Real Madrid score (5/11 odds)
        if goal_chance == 5:
            penalty("Real Madrid", minute)
        else:
            normal_goal("Real Madrid", minute)
    return

def penalty(team: str, minute: int):
    """
    Simulates a penalty for the given team at the given minute.

    80% chance of the penalty being scored, 20% chance of it being missed.

    @param team: the team awarded the penalty ("Barcelona" or "Real Madrid").
    @param minute: the current minute of the match being simulated.
    """
    print(f"{minute}: Penalty awarded to {team}!")
    input("Press Enter to simulate the penalty... ")
    goal_chance = random.randint(1, 100)
    # Find the player dict with the highest goalScoringAbility
    best_player_stats = max(current_XI[team].values(), key=lambda stats: stats["goalScoringAbility"])
    best_player_name = best_player_stats["name"]
    if goal_chance > 20:  # 80% chance of scoring the penalty
        return update_on_goal(team, minute, best_player_name, "None", True)
    else:
        print(f"{best_player_name} has missed the penalty!")
        print(f"{minute}:\t{current_stats['Goals']['Barcelona']} - {current_stats['Goals']['Real Madrid']} ...")
        input("Press Enter to continue... ")
        update_events(team, minute, best_player_name, "None", False, True)
        return

def normal_goal(team: str, minute: int):
    """
    Assigns a goal scorer and assist provider for a normal goal scored by the given team at the given minute, and updates the match stats and events accordingly.

    @param team: the team that scored the goal ("Barcelona" or "Real Madrid").
    @param minute: the current minute of the match being simulated.
    """
    goal_raffle = []
    assist_raffle = []
    for stats in current_XI[team].values():
        goal_raffle.extend([stats["name"]] * stats["goalScoringAbility"])
        assist_raffle.extend([stats["name"]] * stats["assistingAbility"])
        assist_raffle.extend(["None"] * (stats["assistingAbility"]//2))
    goal_scorer = random.choice(goal_raffle)
    assist_scorer = random.choice(assist_raffle)   
    return update_on_goal(team, minute, goal_scorer, assist_scorer, False)

def update_on_goal(team: str, minute: int, goal_scorer: str, assist_scorer: str, penalty: bool):
    """
    Updates the match stats and events when a goal is scored.

    @param team: the team that scored the goal ("Barcelona" or "Real Madrid").
    @param minute: the current minute of the match being simulated.
    @param goal_scorer: the player who scored the goal.
    @param assist_scorer: the player who provided the assist.
    @param penalty: a boolean indicating whether the goal was scored from a penalty.
    """
    current_stats["Goals"][team] += 1
    if penalty == True:
        print(f"{team} scored the penalty! Penalty converted by {goal_scorer}.")
        update_events(team, minute, goal_scorer, assist_scorer, True, False)
    elif assist_scorer == "None" or assist_scorer == goal_scorer:
        print(f"{team} scored! {goal_scorer} scored with an assist from None.")
        update_events(team, minute, goal_scorer, assist_scorer, False, False)
    else:
        print(f"{team} scored! {goal_scorer} scored with an assist from {assist_scorer}.")
        update_events(team, minute, goal_scorer, assist_scorer, False, False)
    print(f"{minute}:\t{current_stats["Goals"]["Barcelona"]} - {current_stats["Goals"]["Real Madrid"]} ...")
    input("Press Enter to continue... ")

def update_events(team: str, minute: int, goal_scorer: str, assist_scorer: str, penalty: bool, penalty_missed: bool):
    """
    Updates the events dictionary with information about goals scored during the match.

    @param team: the team that scored the goal ("Barcelona" or "Real Madrid").
    @param minute: the current minute of the match being simulated.
    @param goal_scorer: the player who scored the goal.
    @param assist_scorer: the player who provided the assist.
    @param penalty: a boolean indicating whether the goal was scored from a penalty.
    @param penalty_missed: a boolean indicating whether a penalty was missed.
    """
    if minute in events.keys():
        if penalty_missed == True:
            events[minute]["team"].append("(Penalty Missed) " + team)
            events[minute]["goal_scorer"].append(goal_scorer)
            events[minute]["assist_scorer"].append("None")
        elif penalty == True:
            events[minute]["team"].append(team)
            events[minute]["goal_scorer"].append(goal_scorer + "(P)")
            events[minute]["assist_scorer"].append("None")
        else:
            events[minute]["team"].append(team)
            events[minute]["goal_scorer"].append(goal_scorer)
            events[minute]["assist_scorer"].append(assist_scorer if assist_scorer != goal_scorer else "None")
    else:
        if penalty_missed == True:
            events[minute] = {
                "team": ["(Penalty Missed) " + team],
                "goal_scorer": [goal_scorer],
                "assist_scorer": ["None"]}
        elif penalty == True:
            events[minute] = {
                "team": [team],
                "goal_scorer": [goal_scorer + "(P)"],
                "assist_scorer": ["None"]}
        else:
            events[minute] = {
                "team": [team],
                "goal_scorer": [goal_scorer],
                "assist_scorer": [assist_scorer if assist_scorer != goal_scorer else "None"]}

def man_of_the_match():
    """
    Determines the man of the match based on goal contributions (goals + assists) and displays the result.
    """
    contributions = {}
    for event in events.values():
        for event_during_minute in range(len(event["team"])):
            if "(Penalty Missed)" in event["team"][event_during_minute]:
                continue
            else:
                # Count the goal contribution for the goal scorer and assist provider (if there is one).
                goal_scorer = event["goal_scorer"][event_during_minute]
                if "(P)" in goal_scorer:
                    goal_scorer = goal_scorer.replace("(P)", "")
                if goal_scorer in contributions:
                    contributions[goal_scorer] += 1
                else:
                    contributions[goal_scorer] = 1
                assist_scorer = event["assist_scorer"][event_during_minute]
                if assist_scorer != "None":
                    if assist_scorer in contributions:
                        contributions[assist_scorer] += 1
                    else:
                        contributions[assist_scorer] = 1
    motm_candidates = [player for player, contribution in contributions.items() if contribution == max(contributions.values()) 
                       and player != "None"]
    if len(motm_candidates) == 0:
        for stats in current_XI["Barcelona"].values():
            motm_candidates.append(stats["name"])
        for stats in current_XI["Real Madrid"].values():
            motm_candidates.append(stats["name"])
        motm = random.choice(motm_candidates)
    else:
        motm = random.choice(motm_candidates)
    print(f"\nMan of the Match: {motm}!")
    return

input("\nPress Enter to start the El Classico match simulation... ")
simulate_match()
input("\nMatch simulation ended. Press Enter to exit... ")
quit
