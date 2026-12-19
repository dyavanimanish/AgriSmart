<<<<<<< HEAD
import os
=======
>>>>>>> 7ee6764fc9bbb429936f85749bf37cba9a69c22c
import requests
import random
from datetime import datetime, timedelta

class PricePredictionModel:
    def __init__(self):
        # ←←← PUT YOUR API NINJAS KEY HERE ←←←
<<<<<<< HEAD
        self.api_key = os.environ.get("API_NINJAS_KEY", "")
=======
        self.api_key = "7MhlQsfHFvFWV3tnOEg4olFHO2jHlRdR6usKcC7v"  # Replace this!
>>>>>>> 7ee6764fc9bbb429936f85749bf37cba9a69c22c
        self.base_url = "https://api.api-ninjas.com/v1/commodityprice"
        
        # Approximate exchange rate USD → INR (update occasionally or fetch dynamically if needed)
        self.usd_to_inr = 90.8  # current mid-market rate ~Feb 2026
        
        # Bushel to kg conversion factors
        self.bushel_to_kg = {
            "wheat": 27.2155,   # standard wheat bushel
            "corn": 25.4012,    # standard corn/maize bushel
            "rice": 1.0         # rice is usually per cwt or other, but API may vary – approximate
        }

    def predict(self, crop_name):
        crop_name = crop_name.strip().lower()

        # Map common Indian crop names to API symbols
        crop_map = {
            "rice": "rice",
            "wheat": "wheat",
            "maize": "corn",
            "corn": "corn",
            "makka": "corn",
            "soybean": "soybean",
            "cotton": "cotton"
        }

        symbol = crop_map.get(crop_name, crop_name)

        try:
<<<<<<< HEAD
            if not self.api_key or False:
=======
            if not self.api_key or self.api_key == "YOUR_API_NINJAS_KEY_HERE":
>>>>>>> 7ee6764fc9bbb429936f85749bf37cba9a69c22c
                raise Exception("API key not configured")

            headers = {'X-Api-Key': self.api_key}
            response = requests.get(f"{self.base_url}?name={symbol}", headers=headers, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                price_usd = float(data.get('price', 0))  # usually per bushel
                
                # Convert to INR per bushel
                price_inr_bushel = price_usd * self.usd_to_inr
                
                # Convert to per kg
                kg_per_bushel = self.bushel_to_kg.get(symbol, 25.0)  # default fallback
                current_price_kg = round(price_inr_bushel / kg_per_bushel, 2)
                
                # Generate 7-day forecast (small realistic variation)
                prices_kg = []
                for _ in range(7):
                    variation = random.uniform(-2, 4)  # slight upward bias possible
                    day_price = round(current_price_kg * (1 + variation / 100), 2)
                    prices_kg.append(day_price)

                return {
                    "success": True,
                    "crop_name": crop_name.title(),
                    "current_price_kg": current_price_kg,
                    "currency": "INR",
                    "unit": "per kg",
                    "prices_7days": prices_kg,
                    "statistics": {
                        "min": round(min(prices_kg), 2),
                        "max": round(max(prices_kg), 2),
                        "avg": round(sum(prices_kg) / len(prices_kg), 2)
                    },
                    "source": "API Ninjas (converted to INR/kg)",
                    "note": "Approximate retail/mandi equivalent – actual local prices may vary"
                }
            else:
                raise Exception(f"API returned {response.status_code}")

        except Exception as e:
            print(f"[Price API Error] {e} → Using fallback")
            # Fallback demo data in ₹/kg
            base_prices = {"wheat": 25.0, "rice": 35.0, "maize": 18.0}
            current = base_prices.get(crop_name, 25.0)
            prices = [round(current + random.uniform(-2, 4), 2) for _ in range(7)]
            return {
                "success": True,
                "crop_name": crop_name.title(),
                "current_price_kg": current,
                "currency": "INR",
                "unit": "per kg",
                "prices_7days": prices,
                "statistics": {
                    "min": round(min(prices), 2),
                    "max": round(max(prices), 2),
                    "avg": round(sum(prices) / len(prices), 2)
                },
                "source": "Demo / Approximate mandi rates",
                "note": "API unavailable – using sample Indian market rates"
            }