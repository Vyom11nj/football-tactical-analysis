import dash
from dash import html, dcc, Input, Output
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from scipy.spatial import ConvexHull
import os

# ========== Load Tracking Data ==========
home_file = '/Users/vyomchaplot/Football Tactical analysis/data/Sample_Game_1_RawTrackingData_Home_Team.csv'
away_file = '/Users/vyomchaplot/Football Tactical analysis/data/Sample_Game_1_RawTrackingData_Away_Team.csv'

def load_tracking_data(file_path):
    df = pd.read_csv(file_path, header=3)
    df = df.dropna(axis=1, how='all')
    df.columns = [str(col) for col in df.columns]
    return df

home_df = load_tracking_data(home_file)
away_df = load_tracking_data(away_file)

def get_player_columns(df):
    cols = df.columns
    coords = [(cols[i], cols[i+1]) for i in range(0, len(cols)-1, 2)]
    return coords[:-1]  # Exclude ball position

home_players = get_player_columns(home_df)
away_players = get_player_columns(away_df)

# ========== Dash App ==========
app = dash.Dash(__name__)
app.title = "Football Tactical Dashboard"

app.layout = html.Div([
    html.H2("⚽ Football Tactical Dashboard", style={'textAlign': 'center', 'fontWeight': 'bold'}),
    dcc.Tabs([
        dcc.Tab(label="Player Heatmap", children=[
            html.Label("Select Team"),
            dcc.Dropdown(id='heatmap-team', options=[
                {'label': 'Home', 'value': 'home'},
                {'label': 'Away', 'value': 'away'}
            ], value='home'),

            html.Label("Select Player"),
            dcc.Dropdown(id='heatmap-player'),

            dcc.Graph(id='player-heatmap')
        ]),
        dcc.Tab(label="Passing Network (Interactive)", children=[
            html.Label("Select Team"),
            dcc.Dropdown(id='network-team', options=[
                {'label': 'Home', 'value': 'home'},
                {'label': 'Away', 'value': 'away'}
            ], value='home'),
            dcc.Graph(id='passing-network')
        ]),
        dcc.Tab(label="Formation Detection", children=[
            html.Label("Select Team"),
            dcc.Dropdown(id='formation-team', options=[
                {'label': 'Home', 'value': 'home'},
                {'label': 'Away', 'value': 'away'}
            ], value='home'),
            dcc.Graph(id='formation-plot')
        ]),
        dcc.Tab(label="Ball Possession Map", children=[
            dcc.Graph(id='possession-plot')
        ]),
        dcc.Tab(label="Convex Hull - Team Shape", children=[
            html.Label("Select Team"),
            dcc.Dropdown(id='hull-team', options=[
                {'label': 'Home', 'value': 'home'},
                {'label': 'Away', 'value': 'away'}
            ], value='home'),
            dcc.Graph(id='hull-plot')
        ]),
        dcc.Tab(label="Advanced Metrics - Distance Covered (Home)", children=[
            dcc.Graph(id='distance-home')
        ]),
        dcc.Tab(label="Advanced Metrics - Distance Covered (Away)", children=[
            dcc.Graph(id='distance-away')
        ]),
    ])
])

# ========== Callbacks ==========

@app.callback(
    Output('heatmap-player', 'options'),
    Input('heatmap-team', 'value')
)
def update_player_dropdown(team):
    players = home_players if team == 'home' else away_players
    return [{'label': f'Player {i+1}', 'value': i} for i in range(len(players))]

@app.callback(
    Output('player-heatmap', 'figure'),
    Input('heatmap-team', 'value'),
    Input('heatmap-player', 'value')
)
def display_heatmap(team, player_idx):
    if player_idx is None:
        return go.Figure()
    df = home_df if team == 'home' else away_df
    players = home_players if team == 'home' else away_players
    x_col, y_col = players[player_idx]
    fig = px.density_heatmap(df, x=x_col, y=y_col, nbinsx=50, nbinsy=50, title=f'Heatmap - Player {player_idx+1}')
    fig.update_layout(xaxis_title='X Position', yaxis_title='Y Position')
    return fig

@app.callback(
    Output('passing-network', 'figure'),
    Input('network-team', 'value')
)
def show_passing_network(team):
    df = home_df if team == 'home' else away_df
    players = home_players if team == 'home' else away_players
    avg_positions = []
    for x_col, y_col in players:
        avg_x = df[x_col].mean()
        avg_y = df[y_col].mean()
        avg_positions.append((avg_x, avg_y))

    fig = go.Figure()
    for i, (x, y) in enumerate(avg_positions):
        fig.add_trace(go.Scatter(x=[x], y=[y], mode='markers+text', name=f'Player {i+1}', text=[f'P{i+1}'], textposition='top center'))

    for i in range(len(avg_positions)-1):
        x0, y0 = avg_positions[i]
        x1, y1 = avg_positions[i+1]
        fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines'))

    fig.update_layout(title=f'Passing Network - {team.title()}', xaxis_title='X', yaxis_title='Y')
    return fig

@app.callback(
    Output('formation-plot', 'figure'),
    Input('formation-team', 'value')
)
def formation_avg_position(team):
    df = home_df if team == 'home' else away_df
    players = home_players if team == 'home' else away_players
    fig = go.Figure()
    for i, (x_col, y_col) in enumerate(players):
        avg_x = df[x_col].mean()
        avg_y = df[y_col].mean()
        fig.add_trace(go.Scatter(x=[avg_x], y=[avg_y], mode='markers+text', name=f'Player {i+1}', text=[f'P{i+1}'], marker=dict(color='red')))
    fig.update_layout(title='Formation Detection - Avg Player Position', xaxis_title='X', yaxis_title='Y')
    return fig

@app.callback(
    Output('possession-plot', 'figure'),
    Input('formation-team', 'value')
)
def ball_possession(_):
    df_home = home_df.copy()
    ball_x_home = df_home.iloc[:, -2]

    home_poss = (ball_x_home < 0).sum()
    away_poss = (ball_x_home >= 0).sum()

    fig = px.pie(values=[home_poss, away_poss], names=['Home', 'Away'], title='Ball Possession Distribution')
    return fig

@app.callback(
    Output('hull-plot', 'figure'),
    Input('hull-team', 'value')
)
def show_convex_hull(team):
    df = home_df if team == 'home' else away_df
    players = home_players if team == 'home' else away_players
    avg_positions = np.array([[df[x].mean(), df[y].mean()] for x, y in players])
    try:
        hull = ConvexHull(avg_positions)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=avg_positions[:,0], y=avg_positions[:,1], mode='markers+text',
                                 text=[f'P{i+1}' for i in range(len(avg_positions))], textposition='top center'))
        for simplex in hull.simplices:
            fig.add_trace(go.Scatter(
                x=[avg_positions[simplex[0], 0], avg_positions[simplex[1], 0]],
                y=[avg_positions[simplex[0], 1], avg_positions[simplex[1], 1]],
                mode='lines',
                line=dict(color='orange')
            ))
        fig.update_layout(title=f'{team.title()} Team Shape (Convex Hull)', xaxis_title='X', yaxis_title='Y')
    except Exception:
        fig = go.Figure()
        fig.update_layout(title="Convex Hull could not be computed")
    return fig

def calculate_distance(df, players):
    distances = []
    for i, (x_col, y_col) in enumerate(players):
        try:
            x = pd.to_numeric(df[x_col], errors='coerce')
            y = pd.to_numeric(df[y_col], errors='coerce')
            valid_mask = x.notna() & y.notna()
            x = x[valid_mask]
            y = y[valid_mask]
            if len(x) < 2:
                distances.append(0)
                continue
            dx = x.diff().fillna(0)
            dy = y.diff().fillna(0)
            dist = np.sqrt(dx ** 2 + dy ** 2).sum()
            distances.append(round(dist, 2))
        except Exception as e:
            print(f"Error calculating distance for Player {i+1}: {e}")
            distances.append(0)
    return distances

@app.callback(
    Output('distance-home', 'figure'),
    Input('distance-home', 'id')
)
def dist_home(_):
    distances = calculate_distance(home_df, home_players)[1:]  # Skip Player 1
    player_labels = [f'Player {i+2}' for i in range(len(distances))]  # Start from Player 2
    df_plot = pd.DataFrame({'Player': player_labels, 'Distance': distances})
    df_plot = df_plot.sort_values(by='Distance', ascending=True)

    fig = px.bar(
        df_plot, x='Distance', y='Player', orientation='h',
        title="Total Distance Covered by Home Team Players",
        labels={'Distance': 'Distance Covered (meters)', 'Player': 'Player'},
        color_discrete_sequence=['#1f77b4'],
        hover_data={'Distance': ':.2f'}
    )
    fig.update_layout(yaxis=dict(dtick=1))
    return fig

@app.callback(
    Output('distance-away', 'figure'),
    Input('distance-away', 'id')
)
def dist_away(_):
    distances = calculate_distance(away_df, away_players)[1:]  # Skip Player 1
    player_labels = [f'Player {i+2}' for i in range(len(distances))]  # Start from Player 2
    df_plot = pd.DataFrame({'Player': player_labels, 'Distance': distances})
    df_plot = df_plot.sort_values(by='Distance', ascending=True)

    fig = px.bar(
        df_plot, x='Distance', y='Player', orientation='h',
        title="Total Distance Covered by Away Team Players",
        labels={'Distance': 'Distance Covered (meters)', 'Player': 'Player'},
        color_discrete_sequence=['orange'],
        hover_data={'Distance': ':.2f'}
    )
    fig.update_layout(yaxis=dict(dtick=1))
    return fig

if __name__ == '__main__':
    app.run(debug=True)