class SmartPricingEngine:
    def __init__(self, base_price=100.0):
        self.base_price = base_price

    def calculate_price(self, weather, is_peak, current_occupancy):
        """
        Logic for the Team B Pricing & Product Decision Module.
        """
        price = self.base_price
        
        # 1. Seasonality Surge
        if is_peak:
            price *= 1.25 # +25% for holidays/weekends
            
        # 2. Weather Elasticity
        weather_mods = {'Sunny': 1.0, 'Cloudy': 0.9, 'Rainy': 0.75}
        price *= weather_mods.get(weather, 1.0)
        
        # 3. Real-time Capacity Factor
        if current_occupancy > 0.90:
            price *= 1.15 # Surge pricing for high density
            
        return round(price, 2)

    def get_strategy_narrative(self, weather, price):
        """
        AI Narrative Module: Generates business reasoning for the dashboard.
        """
        if weather == 'Rainy':
            return f"Action: Apply 25% weather discount. Trigger 'Rainy Day Bundle' at ${price}."
        return f"Action: Maintain optimized rate of ${price}."