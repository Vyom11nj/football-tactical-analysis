import pandas as pd
import numpy as np
import plotly.express as px

def plot_distance_covered(df, team='home'):
    distance_dict = {}

    # Drop unnecessary first 3 columns (Period, Frame, Time)
    df = df.iloc[:, 3:]

    # Get all column names
    coords = df.columns.tolist()

    # Loop through every pair of columns (x, y)
    for i in range(0, len(coords) - 1, 2):
        x_col = coords[i]
        y_col = coords[i + 1]

        # Skip if either column has too many NaNs
        if df[x_col].isna().all() or df[y_col].isna().all():
            continue

        x = df[x_col].fillna(method='ffill')
        y = df[y_col].fillna(method='ffill')

        dx = x.diff().fillna(0)
        dy = y.diff().fillna(0)
        distance = np.sqrt(dx ** 2 + dy ** 2)

        player_label = f"Player {i//2 + 1}"
        distance_dict[player_label] = distance.sum() * 105  # Assuming 105m pitch

    # Convert dictionary to DataFrame
    dist_df = pd.DataFrame(list(distance_dict.items()), columns=["Player", "Distance (m)"])
    dist_df = dist_df.sort_values(by="Distance (m)", ascending=False)

    fig = px.bar(dist_df, x="Distance (m)", y="Player", orientation='h',
                 title=f"Total Distance Covered by {team.title()} Team Players",
                 color_discrete_sequence=["#1f77b4"])

    fig.update_layout(xaxis_title="Distance Covered (meters)", yaxis_title="")

    return fig