# Gamelytics Order Fulfillment Optimization 🏭📦

This project was developed as part of a Business Analytics simulation on [Gamelytics.net](https://www.gamelytics.net/order-fulfillment-game.html).  
The objective was to minimize **total operational costs** for a 30-day order fulfillment center through data-driven staffing and capacity decisions.

---

##  Project Overview
You are the manager of an eCommerce fulfillment center for “Nile.com,” responsible for shipping all customer orders the same day.  
Each day you decide how many fulfillment stations (workers) to operate:
- Each **station costs $100/day** and can fulfill **100 orders**.
- Each **unfulfilled order** incurs a **$5 penalty per day** until shipped.

The challenge is to **balance staffing cost and penalty cost** while adapting to random daily order volumes.  
The project applies simulation, forecasting, and optimization techniques to achieve minimum total cost over 30 simulated days.

---

##  Approach
- **Automated data collection** using `Selenium` to run the simulation and log daily results.
- **Dynamic decision algorithm** (`thought_philosophy.py`): forecasts demand using a moving average and adjusts station counts based on backlog.
- **Parameter tuning strategy** (`tuning_philosophy.py`): grid-search logic to find optimal backlog cutoffs and thresholds.
- **Data visualization & summary metrics** (`DataVis.py`, `macro.py`): evaluate fulfillment rate, backlog trends, and total cost performance.

---

##  Tools & Libraries
- **Python** – simulation logic and optimization
- **Pandas** – data cleaning and aggregation
- **Matplotlib / Seaborn** – visualization
- **Selenium** – automated game interaction
- **NumPy** – demand forecasting and performance metrics

---

##  Key Insights
- Maintaining ~5 stations balanced labor and penalty costs effectively.
- Demand forecasting via moving average stabilized daily decisions and reduced backlog oscillation.
- Dynamic backlog thresholds allowed near-optimal cost performance with minimal overstaffing.

---

##  Repository Structure
order-fulfillment-optimization/
│
├── DataVis.py # Visualization and summary analysis
├── macro.py # Selenium automation and data logging
├── thought_philosophy.py # Demand forecasting and decision strategy
├── tuning_philosophy.py # Parameter tuning and grid search optimization
├── order_fulfillment_game_-_description.pdf
└── README.md


---

##  Author
**Zuhair Saeed**  
Finance & Business Analytics | Saint Louis University  
[github.com/Zuhair3504](https://github.com/Zuhair3504)

