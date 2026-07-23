import pandas as pd
import plotly.graph_objects as go

events = pd.read_csv("data/Sample_Game_1_RawEventsData.csv")

passes = events[events['Type'] == 'PASS']

pass_counts = passes.groupby(['From', 'To']).size().reset_index(name='count')

player_positions = passes.groupby('From')[['Start X', 'Start Y']].mean().reset_index()

player_pos_dict = dict(zip(player_positions['From'], zip(player_positions['Start X'], player_positions['Start Y'])))

fig = go.Figure()

for i, row in pass_counts.iterrows():
    passer = row['From']
    receiver = row['To']
    count = row['count']

    if passer in player_pos_dict and receiver in player_pos_dict:
        x0, y0 = player_pos_dict[passer]
        x1, y1 = player_pos_dict[receiver]
        fig.add_trace(go.Scatter(
            x=[x0, x1], y=[y0, y1],
            mode='lines',
            line=dict(width=count, color='lightblue'),
            hoverinfo='text',
            text=f'{passer} → {receiver}<br>Passes: {count}',
            showlegend=False
        ))

for player, (x, y) in player_pos_dict.items():
    fig.add_trace(go.Scatter(
        x=[x], y=[y],
        mode='markers+text',
        marker=dict(size=10, color='red'),
        text=[player],
        textposition='top center',
        hoverinfo='text',
        showlegend=False
    ))

fig.update_layout(
    title='Passing Network – Full Game',
    xaxis=dict(range=[0, 105], showgrid=False, zeroline=False, showticklabels=False),
    yaxis=dict(range=[0, 68], showgrid=False, zeroline=False, showticklabels=False),
    plot_bgcolor='green',
    width=1000,
    height=650
)

fig.write_html("passing_network_interactive.html")

fig.show()