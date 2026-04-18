import tensorflow as tf
import cv2
import numpy as np

# Load trained model
model = tf.keras.models.load_model("plant_model.h5")

# Class names (change if needed)
classes = ["Healthy", "Diseased"]

# Load image
img = cv2.imread("test.jpg")

# Preprocess
img = cv2.resize(img, (128,128))
img = img / 255.0
img = np.reshape(img, (1,128,128,3))

# Predict
prediction = model.predict(img)

if prediction[0][0] > 0.5:
    result = "Diseased"
else:
    result = "Healthy"

print("Result:", result)