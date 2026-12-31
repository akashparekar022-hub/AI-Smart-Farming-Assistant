
import tensorflow as tf
import numpy as np
import json
from PIL import Image

# Load trained model
model = tf.keras.models.load_model(
    "models/plant_disease_model.keras"
)

# Load class names
with open("models/class_names.json", "r") as file:
    class_names = json.load(file)

def predict_disease(image_path):
    image = Image.open(image_path).convert("RGB")
    image = image.resize((128, 128))

    image_array = np.array(image)
    image_array = np.expand_dims(image_array, axis=0)

    predictions = model.predict(image_array)

    predicted_index = np.argmax(predictions[0])
    disease_name = class_names[predicted_index]
    confidence = float(predictions[0][predicted_index]) * 100

    print("\nPrediction:", disease_name)
    print(f"Confidence: {confidence:.2f}%")

# Test image
image_path = input("Enter leaf image path: ")
predict_disease(image_path)
