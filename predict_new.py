import tensorflow as tf
import cv2
import numpy as np

# Load new model
model = tf.keras.models.load_model("plant_model_new.h5")

# Load image
img = cv2.imread("test.jpg")

if img is None:
    print("❌ Image not found")
    exit()

# Preprocess
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img = cv2.resize(img, (128,128))
img = img / 255.0
img = np.reshape(img, (1,128,128,3))

# Predict
prediction = model.predict(img)
value = prediction[0][0]

print("Prediction Value:", value)

# 🔥 CORRECT LOGIC
if value < 0.5:
    print("🌿 Diseased Plant")
else:
    print("✅ Healthy Plant")