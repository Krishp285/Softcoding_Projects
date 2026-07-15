import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load data
df = pd.read_csv(r"D:\SoftCoding_practice\ml\Regression model\Car details v3.csv")

# Use only simple numeric features
X = df[['km_driven', 'mileage', 'engine', 'max_power', 'torque', 'seats']].copy()
y = df["selling_price"]

# Preprocessing
X['mileage'] = X['mileage'].str.replace(' kmpl', '').str.replace(' km/kg', '').astype(float)
X['engine'] = X['engine'].str.replace(' CC', '').astype(float)
X['max_power'] = X['max_power'].str.replace(' bhp', '').astype(float)
X['torque'] = X['torque'].str.replace(' Nm', '').str.replace(' kgm', '').astype(float)


print(X.head())