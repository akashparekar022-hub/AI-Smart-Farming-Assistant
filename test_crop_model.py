import pickle
import pandas as pd

# Load trained model
with open("models/crop_recommendation_model.pkl", "rb") as file:
    model = pickle.load(file)

# Sample soil and weather data
data = pd.DataFrame([{
    "N": 90,
    "P": 42,
    "K": 43,
    "temperature": 25,
    "humidity": 80,
    "ph": 6.5,
    "rainfall": 200
}])

# Predict crop
prediction = model.predict(data)

print("\nRecommended Crop:", prediction[0])