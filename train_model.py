import json
import os
import numpy as np
import tensorflow as tf

# Load extracted musical notes
with open("notes.json", "r") as file:
    notes = json.load(file)

print("Total notes loaded:", len(notes))

# Check dataset
if len(notes) < 50:
    raise ValueError("Not enough musical notes. Please add more MIDI files.")

# Create vocabulary
pitchnames = sorted(set(notes))
note_to_int = {note: number for number, note in enumerate(pitchnames)}

# Prepare training sequences
sequence_length = 40
network_input = []
network_output = []

for i in range(len(notes) - sequence_length):
    sequence = notes[i:i + sequence_length]

    network_input.append(
        [note_to_int[n] for n in sequence]
    )

    network_output.append(
        note_to_int[notes[i + sequence_length]]
    )

X = np.array(network_input)
y = np.array(network_output)

print("Training sequences:", len(X))
print("Unique musical notes:", len(pitchnames))

# Build LSTM model
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(sequence_length,)),
    tf.keras.layers.Embedding(len(pitchnames), 64),
    tf.keras.layers.LSTM(128, return_sequences=True),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.LSTM(128),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dense(len(pitchnames), activation="softmax")
])

model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)

model.summary()

# Train the model
print("\nStarting LSTM model training...")

model.fit(
    X,
    y,
    epochs=20,
    batch_size=64,
    validation_split=0.1
)

# Save trained model
os.makedirs("model", exist_ok=True)

model.save("model/music_model.keras")

# Save note vocabulary
with open("model/vocabulary.json", "w") as file:
    json.dump(pitchnames, file)

print("\nTraining completed successfully!")
print("Model saved inside the model folder.")