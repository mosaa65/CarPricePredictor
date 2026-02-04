import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error
import joblib

# 1. Load Data
data_path = r"c:\Users\rakan\Desktop\AI\CarPricePredictor\car_prices.csv"
print(f"Loading data from {data_path}...")
df = pd.read_csv(data_path)

# 2. Features and Target
X = df[["Brand", "Year", "Mileage", "Condition"]]
y = df["Price"]

# 3. Preprocessing Pipeline
# We need to turn 'Brand' and 'Condition' (text) into numbers.
categorical_features = ["Brand", "Condition"]
numerical_features = ["Year", "Mileage"]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", "passthrough", numerical_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_features),
    ]
)

# 4. Model Pipeline
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(n_estimators=100, random_state=42))
    ]
)

# 5. Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 6. Train
print("Training model...")
model.fit(X_train, y_train)

# 7. Evaluate
print("Evaluating model...")
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
print(f"Mean Absolute Error: {mae:.2f}")

# 8. Save
model_path = r"c:\Users\rakan\Desktop\AI\CarPricePredictor\car_price_model.pkl"
joblib.dump(model, model_path)
print(f"Model saved to {model_path}")
