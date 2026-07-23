import pandas as pd
import plotly.graph_objects as go

events = pd.read_csv("data/Sample_Game_1_RawEventsData.csv")

passes = events[events['Type'] == 'PASS']

pass_counts = passes.groupby(['From', 'To']).size().reset_index(name='count')

player_positions = passes.groupby('From')[['Start X', 'Start Y']].mean().reset_index()

player_pass_totals = passes['From'].value_counts().reset_index()
player_pass_totals.columns = ['Player', 'Passes']

player_teams = passes.groupby('From')['Team'].agg(lambda x: x.mode()[0]).reset_index()
player_teams.columns = ['From', 'Team']

player_positions = player_positions.merge(player_pass_totals, left_on='From', right_on='Player', how='left')
player_positions = player_positions.merge(player_teams, on='From', how='left')

player_pos_dict = dict(zip(player_positions['From'], zip(player_positions['Start X'], player_positions['Start Y'])))
player_team_dict = dict(zip(player_positions['From'], player_positions['Team']))

fig = go.Figure()

for _, row in pass_counts.iterrows():
    passer, receiver, count = row['From'], row['To'], row['count']
    if passer in player_pos_dict and receiver in player_pos_dict:
        x0, y0 = player_pos_dict[passer]
        x1, y1 = player_pos_dict[receiver]
        team = player_team_dict.get(passer, 'Unknown')

        line_color = 'royalblue' if team == 'Home' else 'orange'

        fig.add_trace(go.Scatter(
            x=[x0, x1], y=[y0, y1],
            mode='lines',
            line=dict(width=count / 2, color=line_color),
            hoverinfo='text',
            text=f"<b>{passer} → {receiver}</b><br>Passes: {count}<br>Team: {team}",
            opacity=0.6,
            showlegend=False
        ))

for _, row in player_positions.iterrows():
    team_color = 'blue' if row['Team'] == 'Home' else 'darkorange'
    fig.add_trace(go.Scatter(
        x=[row['Start X']], y=[row['Start Y']],
        mode='markers+text',
        marker=dict(
            size=row['Passes'] * 0.5 + 5,
            color=team_color,
            line=dict(width=1, color='white')
        ),
        text=[row['From']],
        textposition='top center',
        hovertemplate=f"<b>{row['From']} ({row['Team']})</b><br>Avg Position: ({row['Start X']:.1f}, {row['Start Y']:.1f})<br>Total Passes: {row['Passes']}",
        showlegend=False
    ))

fig.update_layout(
    title=' Passing Network – Full Game (Home vs Away)',
    xaxis=dict(range=[-5, 110], showgrid=False, zeroline=False, visible=False),
    yaxis=dict(range=[-5, 73], showgrid=False, zeroline=False, visible=False),
    plot_bgcolor='rgb(34, 139, 34)',
    width=1300,
    height=900,
    hovermode='closest',
    margin=dict(l=20, r=20, t=60, b=20)
)

fig.write_html("passing_network_home_away.html")

fig.show()