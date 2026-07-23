import pandas as pd
import numpy as np
from scipy.spatial import ConvexHull
import plotly.graph_objects as go
import webbrowser

# Load tracking data
df = pd.read_csv("data/Sample_Game_1_RawTrackingData_Away_Team.csv", header=1)

# Rename known columns
df.rename(columns={
    'Unnamed: 1': 'Frame',
    'Unnamed: 2': 'Time'
}, inplace=True)

# Ensure numeric frame values
df = df[pd.to_numeric(df["Frame"], errors="coerce").notnull()]
df["Frame"] = df["Frame"].astype(int)

# Identify valid player x-y column pairs
columns = df.columns.tolist()
player_cols = []
for i in range(3, len(columns) - 1, 2):  # skip metadata, start from player cols
    x = columns[i]
    y = columns[i + 1]
    if df[x].dtype == 'object' or df[y].dtype == 'object':
        try:
            df[[x, y]] = df[[x, y]].astype(float)
        except:
            continue
    player_cols.append((x, y))

# Find a frame with at least 3 valid player positions
valid_frame = None
for _, row in df.iterrows():
    positions = []
    for x_col, y_col in player_cols:
        x, y = row[x_col], row[y_col]
        if pd.notna(x) and pd.notna(y):
            positions.append([x, y])
    if len(positions) >= 3:
        valid_frame = row
        break

if valid_frame is None:
    raise ValueError("No valid frame found with at least 3 player positions.")

# Extract player positions
positions = []
labels = []
for idx, (x_col, y_col) in enumerate(player_cols):
    x, y = valid_frame[x_col], valid_frame[y_col]
    if pd.notna(x) and pd.notna(y):
        positions.append([x, y])
        labels.append(f"P{idx+1}")

positions = np.array(positions)
hull = ConvexHull(positions)

# Plot
fig = go.Figure()

# Add pitch outline
fig.update_layout(
    title="Away Team Convex Hull Formation",
    xaxis=dict(range=[0, 1], title="X position"),
    yaxis=dict(range=[0, 1], title="Y position"),
    plot_bgcolor="green",
    paper_bgcolor="white",
    width=800,
    height=600
)

# Draw convex hull
for simplex in hull.simplices:
    fig.add_trace(go.Scatter(
        x=positions[simplex, 0],
        y=positions[simplex, 1],
        mode='lines',
        line=dict(color='white'),
        showlegend=False
    ))

# Draw player points
fig.add_trace(go.Scatter(
    x=positions[:, 0],
    y=positions[:, 1],
    mode='markers+text',
    marker=dict(color='blue', size=10),
    text=labels,
    textposition="top center",
    name="Players"
))

# Save and open
html_path = "outputs/convex_hull_away.html"
fig.write_html(html_path)
webbrowser.open(html_path)