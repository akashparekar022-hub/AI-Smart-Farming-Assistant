
import os
import json
import tensorflow as tf
import numpy as np

from pathlib import Path
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint

# 1. Dataset location
DATASET_PATH = Path(
    "dataset/PlantVillage/PlantVillage"
)

MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

# 2. Training settings
IMAGE_SIZE = (128, 128)
BATCH_SIZE = 32
EPOCHS = 10

print("Loading PlantVillage dataset...")

# 3. Load training images
train_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="training",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int"
)

# 4. Load validation images
val_ds = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int"
)

class_names = train_ds.class_names
num_classes = len(class_names)

print("\nDisease categories:")
for name in class_names:
    print(name)

# 5. Calculate class weights
image_extensions = {".jpg", ".jpeg", ".png", ".bmp"}

counts = []
for name in class_names:
    folder = DATASET_PATH / name
    count = sum(
        1 for file in folder.iterdir()
        if file.is_file()
        and file.suffix.lower() in image_extensions
    )
    counts.append(count)

total = sum(counts)

class_weights = {
    i: total / (num_classes * count)
    for i, count in enumerate(counts)
    if count > 0
}

# 6. Prepare datasets
AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.prefetch(AUTOTUNE)
val_ds = val_ds.prefetch(AUTOTUNE)

# 7. Build CNN model
model = models.Sequential([
    layers.Input(shape=(128, 128, 3)),

    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.1),
    layers.RandomZoom(0.1),

    layers.Rescaling(1.0 / 255),

    layers.Conv2D(32, (3, 3), activation="relu"),
    layers.MaxPooling2D(),

    layers.Conv2D(64, (3, 3), activation="relu"),
    layers.MaxPooling2D(),

    layers.Conv2D(128, (3, 3), activation="relu"),
    layers.MaxPooling2D(),

    layers.Flatten(),
    layers.Dense(128, activation="relu"),
    layers.Dropout(0.5),

    layers.Dense(num_classes, activation="softmax")
])

# 8. Compile model
model.compile(
    optimizer="adam",
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# 9. Training callbacks
callbacks = [
    EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    ),
    ModelCheckpoint(
        "models/best_model.keras",
        monitor="val_accuracy",
        save_best_only=True
    )
]

# 10. Train model
print("\nStarting AI model training...")

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=EPOCHS,
    class_weight=class_weights,
    callbacks=callbacks
)

# 11. Evaluate model
loss, accuracy = model.evaluate(val_ds)

print("\nValidation accuracy:", round(accuracy * 100, 2), "%")

# 12. Save final model and labels
model.save("models/plant_disease_model.keras")

with open("models/class_names.json", "w") as file:
    json.dump(class_names, file, indent=4)

print("\nTraining completed!")
print("Model saved inside models folder.")
