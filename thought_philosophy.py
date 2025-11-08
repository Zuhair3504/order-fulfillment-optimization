# thought_philosophy.py

def predict_next_day_demand(order_history: list[int], window: int = 3) -> int:
    """
    Predict tomorrow's demand using simple moving average.
    """
    if len(order_history) < window:
        return int(sum(order_history) / len(order_history)) if order_history else 900  # fallback
    return int(sum(order_history[-window:]) / window)


def decide_stations_forecasted(
    new_orders: int,
    backlog: int,
    order_history: list[int],
    forecast_weight: float = 0.15,
    base_station_cap: int = 5,
    emergency_cap: int = 6,
    penalty_trigger_threshold: int = 1000
) -> int:
    """
    Forecast-aware strategy:
    - Caps daily stations at 5 unless penalty risk exceeds threshold
    - Uses forecasted demand with low weight to smooth planning
    """

    predicted = predict_next_day_demand(order_history)
    forecast_demand = int(predicted * forecast_weight)

    total_demand = backlog + new_orders + forecast_demand
    estimated_penalty = max(0, total_demand - (base_station_cap * 100)) * 5

    # If penalty is tolerable, stay within base cap
    if estimated_penalty <= penalty_trigger_threshold:
        station_range = range(0, base_station_cap + 1)
    else:
        # Allow up to emergency_cap for just-in-time recovery
        station_range = range(0, emergency_cap + 1)

    best_cost = float('inf')
    best_s = 0

    for s in station_range:
        capacity = s * 100
        unfulfilled = max(0, total_demand - capacity)
        cost = s * 100 + unfulfilled * 5

        if cost < best_cost:
            best_cost = cost
            best_s = s

    return best_s
