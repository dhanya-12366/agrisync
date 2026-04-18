import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras import layers, models

# Dataset
train_datagen = ImageDataGenerator(rescale=1./255, validation_split=0.2)

train = train_datagen.flow_from_directory(
    "dataset",
    target_size=(128,128),
    batch_size=16,
    class_mode='binary',
    subset='training'
)

val = train_datagen.flow_from_directory(
    "dataset",
    target_size=(128,128),
    batch_size=16,
    class_mode='binary',
    subset='validation'
)

# Pretrained model
base_model = MobileNetV2(input_shape=(128,128,3), include_top=False, weights='imagenet')
base_model.trainable = False

# Add layers
model = models.Sequential([
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(1, activation='sigmoid')
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Train
model.fit(train, validation_data=val, epochs=5)

# Save
model.save("plant_model_new.h5")

print("✅ New model trained!")