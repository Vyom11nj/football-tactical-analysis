import pandas as pd

file_path = "data/Sample_Game_1_RawTrackingData_Home_Team.csv"
df = pd.read_csv(file_path, header=3)

print("\n🔍 First 5 column names:")
print(df.columns[:15])

print("\n🧪 First 3 rows of data:")
print(df.head(3))

print("\n🔢 Column data types:")
print(df.dtypes)