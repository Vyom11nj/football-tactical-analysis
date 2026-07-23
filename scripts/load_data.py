import os
import pandas as pd

def load_tracking_data():
    data_path = os.path.join(os.path.dirname(__file__), '../data')

    home_df = pd.read_csv(os.path.join(data_path, 'Sample_Game_1_RawTrackingData_Home_Team.csv'), skiprows=2)
    away_df = pd.read_csv(os.path.join(data_path, 'Sample_Game_1_RawTrackingData_Away_Team.csv'), skiprows=2)
    events_df = pd.read_csv(os.path.join(data_path, 'Sample_Game_1_RawEventsData.csv'))

    home_df = home_df.apply(pd.to_numeric, errors='coerce')
    away_df = away_df.apply(pd.to_numeric, errors='coerce')

    print(" Home tracking shape:", home_df.shape)
    print(" Away tracking shape:", away_df.shape)
    print(" Events shape:", events_df.shape)

    print("\n Sample cleaned home tracking data:")
    print(home_df.head())

    return home_df, away_df, events_df