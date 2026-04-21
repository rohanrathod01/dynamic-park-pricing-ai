import os
import pandas as pd
import matplotlib
matplotlib.use('Agg') # Ensuring stable saving on Windows
import matplotlib.pyplot as plt
import seaborn as sns
import time

# Absolute Path Setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data', 'theme_park_data.csv')
PLOTS_DIR = os.path.join(BASE_DIR, 'plots')

from data_generator import generate_theme_park_data
from src.pricing_engine import SmartPricingEngine

def run_analysis():
    os.makedirs(PLOTS_DIR, exist_ok=True)
    
    print("Step 1: Generating Multi-Factor Dataset...")
    generate_theme_park_data(DATA_FILE)
    time.sleep(1)

    if not os.path.exists(DATA_FILE):
        print("❌ Error: Data file not found.")
        return

    df = pd.read_csv(DATA_FILE)
    sns.set_theme(style="whitegrid")
    
    print(f"Step 2: Saving Multi-Factor Visualizations to {PLOTS_DIR}...")

    # --- PLOT 1: WEATHER IMPACT ---
    plt.figure(figsize=(10,6))
    sns.boxplot(x='weather', y='attendance', data=df, palette='viridis')
    plt.title('Factor 1: Weather Impact on Attendance')
    plt.savefig(os.path.join(PLOTS_DIR, '01_weather_impact.png'), bbox_inches='tight')
    plt.close()
    print(" ✅ Saved: 01_weather_impact.png")

    # --- PLOT 2: SEASONALITY & PEAK DAYS (Weekends/Holidays) ---
    plt.figure(figsize=(10,6))
    sns.barplot(x='is_peak', y='attendance', hue='weather', data=df)
    plt.xticks([0, 1], ['Normal Weekday', 'Peak (Weekend/Holiday)'])
    plt.title('Factor 2: Seasonality vs. Weather Intersection')
    plt.legend(title='Weather')
    plt.savefig(os.path.join(PLOTS_DIR, '02_seasonality_analysis.png'), bbox_inches='tight')
    plt.close()
    print(" ✅ Saved: 02_seasonality_analysis.png")

    # --- PLOT 3: MULTI-FACTOR PRICE ELASTICITY ---
    plt.figure(figsize=(10,6))
    # This plot shows how Price, Attendance, Weather, and Peak status all relate
    sns.scatterplot(x='actual_price', y='attendance', hue='weather', style='is_peak', data=df, s=100)
    plt.title('Factor 3: Multi-Factor Price Elasticity')
    plt.legend(title='Legend', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.savefig(os.path.join(PLOTS_DIR, '03_price_elasticity.png'), bbox_inches='tight')
    plt.close()
    print(" ✅ Saved: 03_price_elasticity.png")

    # 3. Decision Module Logic Test
    engine = SmartPricingEngine()
    print(f"\n[DASHBOARD PREVIEW]")
    print(f"Scenario: Rainy Holiday -> Recommended Price: ${engine.calculate_price('Rainy', 1, 0.45)}")
    print(f"Scenario: Sunny Holiday -> Recommended Price: ${engine.calculate_price('Sunny', 1, 0.95)}")
    print(f"\n✅ REPO UPDATED: All factor plots are ready in /plots.")

if __name__ == "__main__":
    run_analysis()