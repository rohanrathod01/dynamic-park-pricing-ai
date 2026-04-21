import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def generate_theme_park_data(output_path='data/theme_park_data.csv', days=365):
    np.random.seed(42)
    start_date = datetime(2025, 1, 1)
    
    # Ensure 'days' is treated as an integer
    num_days = int(days)
    dates = [start_date + timedelta(days=i) for i in range(num_days)]
    
    data = []
    for date in dates:
        is_weekend = 1 if date.weekday() >= 5 else 0
        is_holiday = 1 if date.month in [7, 8, 12] else 0
        is_peak = 1 if (is_weekend or is_holiday) else 0
        
        weather_cat = np.random.choice(['Sunny', 'Cloudy', 'Rainy'], p=[0.6, 0.3, 0.1])
        weather_score = {'Sunny': 1.0, 'Cloudy': 0.9, 'Rainy': 0.6}[weather_cat]
        
        base_demand = np.random.randint(7000, 10000)
        attendance = int(base_demand * (1 + 0.5 * is_peak) * weather_score)
        opt_price = 100 * (1 + 0.3 * is_peak) * weather_score
        
        data.append({
            'date': date.strftime('%Y-%m-%d'),
            'weather': weather_cat,
            'is_peak': is_peak,
            'attendance': attendance,
            'actual_price': round(opt_price, 2)
        })
    
    df = pd.DataFrame(data)
    # Ensure the directory exists before saving
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"✅ Synthetic dataset created at {output_path}")

if __name__ == "__main__":
    generate_theme_park_data()