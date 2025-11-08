import pandas as pd
import os
from glob import glob

# === CONFIG ===
data_dir = "/Users/zuhairsaeed/Library/CloudStorage/OneDrive-Personal/SLU/Machine Learning/Order Fullfiment/Data"

# === Load the most recent CSV ===
csv_files = sorted(glob(os.path.join(data_dir, "*.csv")), key=os.path.getmtime, reverse=True)
latest_csv = csv_files[0]
print(f"📂 Using latest file: {os.path.basename(latest_csv)}")

df = pd.read_csv(latest_csv)
orders_per_day = df["NewOrdersToday"].astype(int).tolist()


# === Smart Station Decision Strategy ===
def tuned_decide_stations(new_orders, backlog, max_stations=20,
                          low_backlog_cutoff=300, mid_backlog_cutoff=600):

    total_demand = new_orders + backlog

    if backlog < low_backlog_cutoff:
        return 3
    elif backlog < mid_backlog_cutoff:
        return 4

    # Brute-force fallback
    best_cost = float('inf')
    best_s = 0

    for s in range(0, max_stations + 1):
        capacity = s * 100
        unfulfilled = max(0, total_demand - capacity)
        cost = s * 100 + unfulfilled * 5
        if cost < best_cost:
            best_cost = cost
            best_s = s

    return best_s


# === Simulation Loop ===
def run_simulation(low_cutoff, mid_cutoff):
    backlog = 0
    results = []

    for day, new_orders in enumerate(orders_per_day, start=1):
        stations = tuned_decide_stations(
            new_orders, backlog,
            low_backlog_cutoff=low_cutoff,
            mid_backlog_cutoff=mid_cutoff
        )
        capacity = stations * 100
        fulfilled = min(backlog + new_orders, capacity)
        unfulfilled = backlog + new_orders - fulfilled
        station_cost = stations * 100
        penalty_cost = unfulfilled * 5
        total_cost = station_cost + penalty_cost

        results.append({
            "Day": day,
            "Stations": stations,
            "NewOrdersToday": new_orders,
            "BacklogStart": backlog,
            "OrdersFulfilled": fulfilled,
            "Unfulfilled": unfulfilled,
            "StationCost": station_cost,
            "PenaltyCost": penalty_cost,
            "TotalCost": total_cost
        })

        backlog = unfulfilled

    return pd.DataFrame(results)


# === Grid Search ===
results = []

for low in [200, 300, 400, 500]:
    for mid in [500, 600, 700, 800]:
        if mid <= low:
            continue

        sim_df = run_simulation(low_cutoff=low, mid_cutoff=mid)

        total_cost = sim_df["TotalCost"].sum()
        avg_stations = sim_df["Stations"].mean()
        fulfill_rate = sim_df["OrdersFulfilled"].sum() / sum(orders_per_day)

        results.append({
            "LowCutoff": low,
            "MidCutoff": mid,
            "TotalCost": total_cost,
            "AvgStations": avg_stations,
            "FulfillmentRate": fulfill_rate
        })

# === Display Summary ===
summary_df = pd.DataFrame(results).sort_values(by="TotalCost")
print("\n Top 10 Parameter Combos by Total Cost:\n")
print(summary_df.head(10))

