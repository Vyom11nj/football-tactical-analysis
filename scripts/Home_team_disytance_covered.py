import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Load data
df = pd.read_csv("data/Sample_Game_1_RawTrackingData_Home_Team.csv", header=1)

# Extract columns from index 3 onward (skip Period, Frame, Time)
columns = df.columns[3:]

# Pair X-Y player columns manually
player_pairs = []
i = 0
while i < len(columns) - 1:
    col_x = columns[i]
    col_y = columns[i + 1]
    if "Player" in col_x and "Unnamed" in col_y:
        player_num = col_x.replace("Player", "")
        player_pairs.append((player_num, col_x, col_y))
        i += 2
    else:
        i += 1  # Skip non-player columns

# Dictionary to store distances and average positions
player_stats = {}

for pid, x_col, y_col in player_pairs:
    try:
        x = pd.to_numeric(df[x_col], errors='coerce')
        y = pd.to_numeric(df[y_col], errors='coerce')
    except:
        continue

    valid = x.notna() & y.notna()
    x = x[valid]
    y = y[valid]

    if len(x) < 2:
        continue

    # Distance in normalized pitch units; scale to 105m pitch
    dx = x.diff().fillna(0)
    dy = y.diff().fillna(0)
    dist = np.sqrt(dx**2 + dy**2).sum() * 105  # scale to meters

    avg_x = x.mean()
    avg_y = y.mean()

    player_stats[pid] = {
        'distance': dist,
        'avg_x': avg_x,
        'avg_y': avg_y
    }

# ---------- Plot Football Pitch and Player Stats ----------
def plot_pitch(ax=None):
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 8))

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_facecolor('green')
    ax.set_xticks([])
    ax.set_yticks([])

    # Pitch outline
    ax.add_patch(patches.Rectangle((0, 0), 1, 1, edgecolor='white', fill=False, lw=2))
    ax.plot([0.5, 0.5], [0, 1], color='white', lw=2)  # half-line
    ax.add_patch(patches.Circle((0.5, 0.5), 0.075, edgecolor='white', fill=False, lw=2))
    ax.add_patch(patches.Circle((0.5, 0.5), 0.005, color='white'))  # center dot

    return ax

# Create the pitch and plot
fig, ax = plt.subplots(figsize=(12, 8))
plot_pitch(ax)

for pid, stats in player_stats.items():
    ax.plot(stats['avg_x'], stats['avg_y'], 'wo', markersize=10)
    ax.text(stats['avg_x'], stats['avg_y'], f"{pid}\n{int(stats['distance'])}m",
            ha='center', va='center', color='black', fontsize=9, weight='bold')

plt.title("🏃‍♂️ Home Team: Player Distance Covered with Average Positions", fontsize=14)
plt.tight_layout()
plt.show()