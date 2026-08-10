raw_players = [
    {"player_code": "P301", "rating": 4.5, "status": "active"},
    {"player_code": " p101 ", "rating": 3.0, "status": "active"},
    {"player_code": "P202", "rating": 5.0, "status": "injured"},
    {"player_code": "P102", "rating": 3.5, "status": "inactive"},
    {"player_code": "P302", "rating": 4.0, "status": "active"},
    {"player_code": "C302", "rating": 4.0, "status": "active"}
]

def search_players(players, max_rating, status=None):
    found_player = []
    for player in players:
        if player.get('rating') <= max_rating and status.lower() == player.get('status'):
            found_player.append(player)
    return found_player


for player in raw_players:
    player['player_code'] = player['player_code'].strip().upper()
    if player['player_code'][0] != "P":
        raw_players.remove(player)

result = search_players(raw_players, 4.0, "inactive")
print (result)

