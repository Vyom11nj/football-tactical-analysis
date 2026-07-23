import pandas as pd
import numpy as np
from scipy.spatial import ConvexHull
import plotly.graph_objects as go

df = pd.read_csv("data/Sample_Game_1_RawTrackingData_Home_Team.csv", header=1)

df.rename(columns={
    'Unnamed: 1': 'Frame',
    'Unnamed: 2': 'Time',
}, inplace=True)

df = df[pd.to_numeric(df["Frame"], errors="coerce").notnull()]
df["Frame"] = df["Frame"].astype(int)

player_cols = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14']
valid_cols = [col for col in player_cols if col in df.columns]

sample_frame = df[df['Frame'] > 45000].iloc[0]

player_positions = []
for col in valid_cols:
    x = pd.to_numeric(sample_frame[col], errors='coerce')
    y = pd.to_numeric(sample_frame.get(f'Unnamed: {df.columns.get_loc(col) + 1}', np.nan), errors='coerce')
    if not pd.isna(x) and not pd.isna(y):
        player_positions.append([x, y])

player_positions = np.array(player_positions)

hull = ConvexHull(player_positions)

fig = go.Figure()

fig.update_layout(
    title="Home Team Convex Hull Formation",
    xaxis=dict(range=[0, 1], title="X position"),
    yaxis=dict(range=[0, 1], title="Y position"),
    plot_bgcolor="green",
    paper_bgcolor="white",
    width=800,
    height=600
)

for simplex in hull.simplices:
    fig.add_trace(go.Scatter(
        x=player_positions[simplex, 0],
        y=player_positions[simplex, 1],
        mode='lines+markers',
        line=dict(color='white'),
        marker=dict(color='red', size=8),
        name='Hull Edge'
    ))

fig.add_trace(go.Scatter(
    x=player_positions[:, 0],
    y=player_positions[:, 1],
    mode='markers+text',
    marker=dict(size=10, color='blue'),
    text=[f"P{i+1}" for i in range(len(player_positions))],
    textposition="top center",
    name="Players"
))

fig.write_html("outputs/convex_hull_home.html")
fig.show()