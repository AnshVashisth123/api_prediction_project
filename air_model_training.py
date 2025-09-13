# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# Load dataset
data = pd.read_csv("city_day.csv")

# Preprocessing
data = data.drop(['City', 'Date', 'AQI_Bucket'], axis=1, errors='ignore')
data = data.dropna(subset=['AQI'])
data = data.fillna(0)

X = data.drop('AQI', axis=1)
y = data['AQI']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)

# Save model & feature names
with open("aqi_model.pkl", "wb") as f:
    pickle.dump({"model": model, "features": X.columns.tolist()}, f)

print("✅ Model trained and saved as aqi_model.pkl")
