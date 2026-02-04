import csv
import random

def generate_data(num_samples=1000):
    brands = {
        "Toyota": 80000,
        "Ford": 85000,
        "BMW": 150000,
        "Honda": 75000
    }
    
    conditions = {
        "Excellent": 1.1,
        "Good": 1.0,
        "Fair": 0.8
    }
    
    # Header
    data = [["Brand", "Year", "Mileage", "Condition", "Price"]]
    
    for _ in range(num_samples):
        brand = random.choice(list(brands.keys()))
        base_price = brands[brand]
        
        year = random.randint(2010, 2026)
        age = 2026 - year
        
        # Newer cars have less mileage generally
        max_mileage = age * 30000
        mileage = random.randint(0, max(5000, max_mileage))
        
        condition = random.choice(list(conditions.keys()))
        cond_factor = conditions[condition]
        
        # Price Calculation Logic
        # 1. Depreciation by age (5% per year)
        age_factor = max(0.4, 1.0 - (age * 0.05))
        
        # 2. Depreciation by mileage (very rough approx: lose 10% value per 50k km)
        mileage_factor = max(0.5, 1.0 - (mileage / 500000))
        
        price = base_price * age_factor * mileage_factor * cond_factor
        
        # Add random noise (+/- 5%)
        noise = random.uniform(0.95, 1.05)
        price = int(price * noise)
        
        data.append([brand, year, mileage, condition, price])
        
    return data

if __name__ == "__main__":
    print("Generating synthetic car data...")
    data = generate_data(2000)
    output_path = r"c:\Users\rakan\Desktop\AI\CarPricePredictor\car_prices.csv"
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(data)
        
    print(f"Data saved to {output_path}")
