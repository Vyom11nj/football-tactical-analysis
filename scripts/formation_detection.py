import pandas as pd
import numpy as np
import plotly.graph_objs as go
import webbrowser


df = pd.read_csv("data/Sample_Game_1_RawTrackingData_Away_Team.csv", header=3)


player_cols = []
columns = df.columns.tolist()
for i, col in enumerate(columns):
    if isinstance(col, str) and "Player" in col:
        player_cols.append(col)          
        if i + 1 < len(columns):
            player_cols.append(columns[i + 1])  


df_clean = df[player_cols].dropna()

if df_clean.empty:
    raise ValueError(" Could not find any valid player positions to show.")


player_avg_positions = []
for i in range(0, len(player_cols), 2):
    x_col = player_cols[i]
    y_col = player_cols[i + 1]
    x = df_clean[x_col].astype(float)
    y = df_clean[y_col].astype(float)
    player_id = x_col
    player_avg_positions.append((player_id, x.mean(), y.mean()))


if len(player_avg_positions) < 7:
    raise ValueError(" Not enough valid player positions to visualize formation.")


fig = go.Figure()

fig.update_layout(
    title="Away Team Formation - Average Player Positions",
    xaxis=dict(range=[0, 1], title="Pitch Width", showgrid=False),
    yaxis=dict(range=[0, 1], title="Pitch Length", showgrid=False),
    plot_bgcolor='green',
    width=850,
    height=600
)

for player_id, x, y in player_avg_positions:
    fig.add_trace(go.Scatter(
        x=[x],
        y=[y],
        mode='markers+text',
        text=[player_id.replace("Player", "")],
        textposition="top center",
        marker=dict(size=14, color="white", line=dict(color="black", width=2))
    ))

output_path = "outputs/formation_away_interactive.html"
fig.write_html(output_path)
webbrowser.open(output_path)
print(f" Formation plot : {output_path}")