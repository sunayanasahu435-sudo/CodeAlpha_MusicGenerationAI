import json
import numpy as np
import tensorflow as tf
from music21 import stream, note

# Load trained model
model = tf.keras.models.load_model("model/music_model.keras")

# Load vocabulary
with open("model/vocabulary.json", "r") as file:
    vocabulary = json.load(file)

# Load original notes
with open("notes.json", "r") as file:
    notes = json.load(file)

# Create note mapping
note_to_int = {n: i for i, n in enumerate(vocabulary)}

# Set sequence length
sequence_length = 40

# Select starting sequence
start = np.random.randint(0, len(notes) - sequence_length)

pattern = [
    note_to_int[n]
    for n in notes[start:start + sequence_length]
]

generated_notes = []

print("Generating new music...")

# Generate 100 new notes
for _ in range(100):

    prediction_input = np.array([pattern])

    prediction = model.predict(
        prediction_input,
        verbose=0
    )[0]

    # Select the next note
    index = np.random.choice(
        len(prediction),
        p=prediction / prediction.sum()
    )

    result = vocabulary[index]

    generated_notes.append(result)

    pattern.append(index)
    pattern = pattern[1:]

# Convert generated notes into MIDI
music = stream.Stream()

for pitch in generated_notes:
    music_note = note.Note(pitch)
    music_note.quarterLength = 0.5
    music.append(music_note)

# Save MIDI file
music.write(
    "midi",
    fp="generated/generated_music.mid"
)

print("\nMusic generated successfully!")
print("Saved at: generated/generated_music.mid")