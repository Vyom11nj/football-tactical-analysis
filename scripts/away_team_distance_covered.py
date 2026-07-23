import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path = "/Users/vyomchaplot/Football Tactical analysis/data/Sample_Game_1_RawTrackingData_Away_Team.csv"
df = pd.read_csv(file_path, header=2)

player_columns = df.columns[3:-2]  # Exclude 'Ball' and final 'Unnamed' columns
player_ids = player_columns[::2]  # Only X columns, skip Y (Unnamed)

player_distances = {}
for player in player_ids:
    x = df[player].astype(float)
    y = df[df.columns[df.columns.get_loc(player) + 1]].astype(float)
    
    dx = x.diff()
    dy = y.diff()
    distance = np.sqrt(dx**2 + dy**2).sum() * 105  # scale to meters
    player_number = player.replace("Player", "")
    player_distances[player_number] = distance

sorted_distances = dict(sorted(player_distances.items(), key=lambda x: x[1], reverse=True))

plt.figure(figsize=(14, 7))
plt.barh(list(sorted_distances.keys()), list(sorted_distances.values()), color="orange")
plt.xlabel("Distance Covered (meters)")
plt.title("Total Distance Covered by Away Team Players")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("away_team_distance_covered.png")
plt.show()