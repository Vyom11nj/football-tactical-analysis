import pandas as pd
import numpy as np

df = pd.read_csv("data/Sample_Game_1_RawTrackingData_Home_Team.csv", header=1)

player_columns = df.columns[3:-2]  
player_ids = player_columns[::2]   


distance_covered = {}

for pid in player_ids:
    x = pd.to_numeric(df[pid], errors='coerce')
    y = pd.to_numeric(df[df.columns[df.columns.get_loc(pid)+1]], errors='coerce')

    dx = x.diff()
    dy = y.diff()
    dist = np.sqrt(dx**2 + dy**2)

    total_dist_meters = dist.sum() * 105  
    distance_covered[pid] = round(total_dist_meters, 2)

distance_df = pd.DataFrame(list(distance_covered.items()), columns=["Player ID", "Distance Covered (m)"])

distance_df = distance_df.sort_values(by="Distance Covered (m)", ascending=False)


import matplotlib.pyplot as plt

plt.figure(figsize=(10,6))
plt.barh(distance_df["Player ID"], distance_df["Distance Covered (m)"])
plt.xlabel("Distance Covered (meters)")
plt.title("Total Distance Covered by Home Team Players")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

distance_df.to_csv("outputs/home_team_distance_covered.csv", index=False)