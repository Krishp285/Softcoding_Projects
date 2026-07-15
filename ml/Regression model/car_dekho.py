import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load data
df = pd.read_csv(r"D:\SoftCoding_practice\ml\Regression model\Car details v3.csv")

# Use only simple numeric features
X = df[['km_driven', 'mileage', 'engine', 'max_power', 'torque', 'seats']].copy()
y = df["selling_price"]

# Preprocessing

# Simple cleaner: take first number from text, convert to float
def to_number(series):
    number_text = series.astype(str).str.extract(r"([-+]?\d*\.?\d+)")[0]
    return pd.to_numeric(number_text, errors="coerce")

# Clean all feature columns
for col in X.columns:
    X[col] = to_number(X[col])

# Remove rows with missing values
valid = X.notna().all(axis=1) & y.notna()
X = X[valid]
y = y[valid]

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)

# Test score
print("R2 Score:", model.score(X_test, y_test))

# Predict selling price for one car
new_car = pd.DataFrame([[30000, 25, 1500, 150, 200, 5]], columns=["km_driven", "mileage", "engine", "max_power", "torque", "seats"])
predicted_price = model.predict(new_car)

print("Predicted selling_price:", predicted_price[0])