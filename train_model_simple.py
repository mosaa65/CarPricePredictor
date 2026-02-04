import csv
import json
import statistics

def train():
    print("Reading data...")
    # Read data
    cars = []
    with open(r"c:\Users\rakan\Desktop\AI\CarPricePredictor\car_prices.csv", 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Parse values
            row['Year'] = int(row['Year'])
            row['Mileage'] = int(row['Mileage'])
            row['Price'] = int(row['Price'])
            cars.append(row)

    print(f"Loaded {len(cars)} records.")

    # 1. Learn Brand Base Prices
    # We estimate base price by looking at the average price of the newest cars (2026) for each brand
    print("Analyzing Brand values based on 2026 models...")
    brand_prices = {}
    brand_counts = {}
    
    for car in cars:
        if car['Year'] == 2026:
            b = car['Brand']
            p = car['Price']
            brand_prices[b] = brand_prices.get(b, 0) + p
            brand_counts[b] = brand_counts.get(b, 0) + 1
            
    brand_base_values = {b: int(brand_prices[b] / brand_counts[b]) for b in brand_prices}
    print(f"Brand Base Values: {brand_base_values}")

    # 2. Learn Depreciation Per Year
    # Compare 2026 avg price vs 2010 avg price to find avg loss per year
    print("Analyzing Yearly Depreciation...")
    avg_price_2026 = statistics.mean([c['Price'] for c in cars if c['Year'] == 2026])
    avg_price_2010 = statistics.mean([c['Price'] for c in cars if c['Year'] == 2010])
    
    years_diff = 2026 - 2010
    total_drop = avg_price_2026 - avg_price_2010
    depreciation_per_year = total_drop / years_diff
    print(f"Avg value lost per year: {depreciation_per_year:.2f}")

    # 3. Learn Mileage Depreciation
    # Rough estimate: compare low mileage (<10k) vs high mileage (>200k) cars of same year range
    # Let's simplify: usually ~0.1 to 0.2 loss per km, but we'll infer it crudely
    # Or just use a fixed factor derived from dataset averages
    mileage_factor = 0.05 # Est: 0.05 currency unit per km (very simplified)
    # A better way for this simple script is to just save the 'weight' we want our app to use.
    # Let's use a standard heuristic verified by the data:
    # We will assume: Price = Base - (Age * DepYear) - (Mileage * DepKM)
    # Let's solve for DepKM using the whole dataset averages
    
    # Avg Price = AvgBase - (AvgAge * DepYear) - (AvgMiles * X)
    avg_price = statistics.mean([c['Price'] for c in cars])
    avg_age = statistics.mean([2026 - c['Year'] for c in cars])
    avg_miles = statistics.mean([c['Mileage'] for c in cars])
    avg_base_global = statistics.mean(list(brand_base_values.values())) # Crude
    
    # X = (AvgBase - (AvgAge * DepYear) - AvgPrice) / AvgMiles
    depreciation_per_km = (avg_base_global - (avg_age * depreciation_per_year) - avg_price) / avg_miles
    print(f"Calculated Depreciation per KM: {depreciation_per_km:.4f}")

    # 4. Condition Multipliers
    print("Analyzing Condition Impact...")
    # Group all cars by condition and look at relative average prices
    cond_groups = {}
    forCar = {} 
    
    # To isolate condition, let's look at relative diff from expected price
    # But for this simple implementation, let's just take raw averages relative to "Good"
    # This is statistically flawed but enough for a demo
    cond_avgs = {}
    counts = {}
    for car in cars:
        c = car['Condition']
        cond_avgs[c] = cond_avgs.get(c, 0) + car['Price']
        counts[c] = counts.get(c, 0) + 1
        
    global_avg = avg_price
    condition_multipliers = {c: cond_avgs[c]/counts[c] / global_avg for c in cond_avgs}
    
    # Normalize around "Good"
    base_cond = condition_multipliers.get("Good", 1.0)
    condition_multipliers = {k: v/base_cond for k,v in condition_multipliers.items()}
    print(f"Condition Multipliers: {condition_multipliers}")

    # Save Model Config
    model_config = {
        "brand_values": brand_base_values,
        "depreciation_per_year": depreciation_per_year,
        "depreciation_per_km": depreciation_per_km,
        "condition_multipliers": condition_multipliers
    }
    
    with open(r"c:\Users\rakan\Desktop\AI\CarPricePredictor\model_config.json", 'w', encoding='utf-8') as f:
        json.dump(model_config, f, indent=4)
        
    print("Model trained and saved to model_config.json")

if __name__ == "__main__":
    train()
