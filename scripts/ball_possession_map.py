import os
import webbrowser

import pandas as pd
import plotly.graph_objects as go

df_home = pd.read_csv("data/Sample_Game_1_RawTrackingData_Home_Team.csv", header=1)
df_away = pd.read_csv("data/Sample_Game_1_RawTrackingData_Away_Team.csv", header=1)

ball_cols_home = df_home.columns[-2:]
ball_cols_away = df_away.columns[-2:]

ball_x = pd.to_numeric(df_home[ball_cols_home[0]], errors='coerce')
ball_y = pd.to_numeric(df_home[ball_cols_home[1]], errors='coerce')

player_cols_home = [col for col in df_home.columns if col not in ball_cols_home and "Unnamed" not in col and col.isdigit()]
player_cols_away = [col for col in df_away.columns if col not in ball_cols_away and "Unnamed" not in col and col.isdigit()]

home_possession = 0
away_possession = 0
total_frames = len(df_home)

for i in range(total_frames):
    bx = ball_x.iloc[i]
    by = ball_y.iloc[i]

    if pd.isna(bx) or pd.isna(by):
        continue

    min_dist_home = float('inf')
    min_dist_away = float('inf')

    for col in player_cols_home:
        x = pd.to_numeric(df_home[col].iloc[i], errors='coerce')
        y = pd.to_numeric(df_home[df_home.columns[df_home.columns.get_loc(col) - 2]].iloc[i], errors='coerce')
        if pd.notna(x) and pd.notna(y):
            dist = ((x - bx)**2 + (y - by)**2)**0.5
            min_dist_home = min(min_dist_home, dist)

    for col in player_cols_away:
        x = pd.to_numeric(df_away[col].iloc[i], errors='coerce')
        y = pd.to_numeric(df_away[df_away.columns[df_away.columns.get_loc(col) - 2]].iloc[i], errors='coerce')
        if pd.notna(x) and pd.notna(y):
            dist = ((x - bx)**2 + (y - by)**2)**0.5
            min_dist_away = min(min_dist_away, dist)

    if min_dist_home < min_dist_away:
        home_possession += 1
    elif min_dist_away < min_dist_home:
        away_possession += 1

total = home_possession + away_possession
home_pct = round((home_possession / total) * 100, 1) if total > 0 else 0
away_pct = round((away_possession / total) * 100, 1) if total > 0 else 0

fig = go.Figure(data=[go.Pie(
    labels=['Home Team', 'Away Team'],
    values=[home_pct, away_pct],
    marker=dict(colors=['#1f77b4', '#ff7f0e']),
    hoverinfo='label+percent+value',
    textinfo='label+percent',
)])

fig.update_layout(
    title_text="Ball Possession Percentage",
    title_x=0.5,
    font=dict(size=18),
)

output_path = "outputs/ball_possession_map.html"
fig.write_html(output_path)
webbrowser.open('file://' + os.path.realpath(output_path))

print(f" Ball possession map : {output_path}")