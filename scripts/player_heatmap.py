import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from mplsoccer import Pitch


# Function to load tracking data
def load_tracking_data(team: str) -> pd.DataFrame:
    file_map = {
        'home': './data/Sample_Game_1_RawTrackingData_Home_Team.csv',
        'away': './data/Sample_Game_1_RawTrackingData_Away_Team.csv'
    }
    path = file_map.get(team)
    if not path or not os.path.exists(path):
        raise FileNotFoundError(f"Tracking data file for {team} team not found at: {path}")
    
    df = pd.read_csv(path, skiprows=2)
    return df

# Get team choice
team = input("Which team’s heatmap do you want to generate? (home/away): ").strip().lower()
df = load_tracking_data(team)

# Extract player column names (every second column is X, next is Y)
columns = df.columns.tolist()
player_columns = [col for col in columns if col.startswith('Player') and 'Unnamed' not in col]

print("\nAvailable players in this team:")
for i, player in enumerate(player_columns, 1):
    print(f"{i}. {player}")

# Ask for player
player_choice = input("\nEnter the player name exactly as shown above (e.g., Player2): ").strip()

# Validate player
if player_choice not in player_columns:
    print(f"\n❌ Error: {player_choice} not found in player list.")
    exit()

# Get player X and Y coordinates
x = pd.to_numeric(df[player_choice], errors='coerce')
y_index = df.columns.get_loc(player_choice) + 1
y_col = df.columns[y_index]
y = pd.to_numeric(df[y_col], errors='coerce')

# Filter out invalid points
mask = (~x.isna()) & (~y.isna())
x = x[mask]
y = y[mask]

# Create pitch
pitch = Pitch(pitch_type='metricasports', pitch_color='grass', line_color='white', pitch_length=105, pitch_width=68)
fig, ax = pitch.draw(figsize=(10, 7))

# Draw heatmap
heatmap_bins = [50, 50]
bin_statistic, xedges, yedges = np.histogram2d(x, y, bins=heatmap_bins, range=[[0, 105], [0, 68]])

pcm = ax.imshow(
    np.rot90(bin_statistic),
    extent=(0, 105, 0, 68),
    cmap='inferno',  # You can also try: 'plasma', 'viridis', 'magma', 'coolwarm', 'hot'
    alpha=0.6
)

# Plot player movement path
ax.plot(x, y, color='red', linewidth=0.4, alpha=0.4, label='Player movement')

# Color bar and title
cbar = plt.colorbar(pcm, ax=ax)
cbar.set_label('Activity Intensity', fontsize=10)

# Labels
ax.set_title(f"Heatmap - {player_choice} ({team.capitalize()} Team)", fontsize=14)
ax.legend(loc='upper right', fontsize=8)

plt.tight_layout()
plt.show()