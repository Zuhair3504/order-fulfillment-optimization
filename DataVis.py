
import pandas as pd
import os
from dotenv import load_dotenv


# Place to store files
load_dote
nv()

data_dir = os.getenv("DATA_DIRECTORY", "./data")
df = pd.read_csv(os.path.join(data_dir, "merge-csv.com__67eacd10076e0.csv"))


# Grab all CSVs in the folder
csv_files = [f for f in os.listdir(data_dir) if f.endswith('.csv')]
csv_paths = [os.path.join(data_dir, f) for f in csv_files]

# Load and label each simulation
all_data = []
for idx, path in enumerate(csv_paths):
    df = pd.read_csv(path)
    df['SimulationRun'] = idx + 1
    all_data.append(df)

# Combine into one DataFrame
df_all = pd.concat(all_data, ignore_index=True)

# Clean and convert
cols = ['Stations', 'NewOrdersToday', 'TotalOrdersReceived', 'TotalOrdersFulfilled', 'TotalOrdersUnfulfilled']
df_all[cols] = df_all[cols].astype(int)

# Add cost and performance metrics
df_all['StationCost'] = df_all['Stations'] * 100
df_all['PenaltyCost'] = df_all['TotalOrdersUnfulfilled'] * 5
df_all['TotalCost'] = df_all['StationCost'] + df_all['PenaltyCost']
df_all['FulfillmentRate'] = df_all['TotalOrdersFulfilled'] / df_all['TotalOrdersReceived']

# Summarize by simulation run
summary = df_all.groupby('SimulationRun').agg({
    'Stations': 'mean',
    'TotalOrdersReceived': 'sum',
    'TotalOrdersFulfilled': 'sum',
    'TotalOrdersUnfulfilled': 'sum',
    'StationCost': 'sum',
    'PenaltyCost': 'sum',
    'TotalCost': 'sum',
    'FulfillmentRate': 'mean'
}).reset_index().sort_values(by='TotalCost')

# Show top 10 lowest cost runs
print(summary.head(10))

import pandas as pd

df = pd.read_csv("/Users/zuhairsaeed/Library/CloudStorage/OneDrive-Personal/SLU/Machine Learning/Order Fullfiment/Data/5s.csv")

df["Stations"] = df["Stations"].astype(int)
df["TotalOrdersUnfulfilled"] = df["TotalOrdersUnfulfilled"].astype(int)

df["StationCost"] = df["Stations"] * 100
df["PenaltyCost"] = df["TotalOrdersUnfulfilled"] * 5
df["TotalCost"] = df["StationCost"] + df["PenaltyCost"]

print("✅ Total Station Cost:", df["StationCost"].sum())
print("❌ Total Penalty Cost:", df["PenaltyCost"].sum())
print("💰 Total Cost:", df["TotalCost"].sum())
import pandas as pd
import os
from glob import glob

data_dir = "/Users/zuhairsaeed/Library/CloudStorage/OneDrive-Personal/SLU/Machine Learning/Order Fullfiment/Data"
csv_files = glob(os.path.join(data_dir, "*.csv"))

best_run = None

for file in csv_files:
    df = pd.read_csv(file)

    if "Stations" not in df.columns or "TotalOrdersUnfulfilled" not in df.columns:
        continue

    df["Stations"] = df["Stations"].astype(int)
    df["TotalOrdersUnfulfilled"] = df["TotalOrdersUnfulfilled"].astype(int)
    df["StationCost"] = df["Stations"] * 100
    df["PenaltyCost"] = df["TotalOrdersUnfulfilled"] * 5
    df["TotalCost"] = df["StationCost"] + df["PenaltyCost"]

    total_cost = df["TotalCost"].sum()
    total_unfulfilled = df["TotalOrdersUnfulfilled"].sum()
    avg_stations = df["Stations"].mean()

    if total_cost == 14500 and total_unfulfilled == 0 and round(avg_stations, 1) == 5.0:
        best_run = file
        break

print("📄 Best run file:", best_run if best_run else "Not found.")
