import pickle
import numpy as np
import pandas as pd

# Load the saved model
model_path = r"D:\SoftCoding_practice\ml\Regression model\best_car_price_model.pkl"
try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    print("Model loaded successfully.")
except FileNotFoundError:
    print("Model file not found. Please train the model first.")
    exit(1)

# Helper function to predict
def predict_car_price(km_driven, mileage, engine, max_power, torque, seats, age, fuel, seller_type, transmission, owner, brand):
    # Construct input dataframe
    input_data = pd.DataFrame([{
        'km_driven': km_driven,
        'mileage_num': mileage,
        'engine_num': engine,
        'max_power_num': max_power,
        'torque_num': torque,
        'seats': seats,
        'age': age,
        'fuel': fuel,
        'seller_type': seller_type,
        'transmission': transmission,
        'owner': owner,
        'brand': brand
    }])
    
    # Predict (model outputs log-transformed value)
    predicted_log = model.predict(input_data)[0]
    predicted_price = np.expm1(predicted_log)
    return predicted_price

# Example prediction
if __name__ == "__main__":
    print("\n--- Example Prediction ---")
    # Maruti Swift Dzire VDI (2014) specs:
    # km_driven = 145500, mileage = 23.4, engine = 1248, max_power = 74, torque = 190, seats = 5, age = 2020 - 2014 = 6
    # fuel = Diesel, seller_type = Individual, transmission = Manual, owner = First Owner, brand = Maruti
    price = predict_car_price(
        km_driven=145500,
        mileage=23.4,
        engine=1248.0,
        max_power=74.0,
        torque=190.0,
        seats=5,
        age=6,
        fuel='Diesel',
        seller_type='Individual',
        transmission='Manual',
        owner='First Owner',
        brand='Maruti'
    )
    print(f"Predicted Price: {price:,.2f} INR (Actual: 450,000 INR)")
