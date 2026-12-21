import os
import json
from music21 import converter, note, chord

DATASET_FOLDER = "dataset"
OUTPUT_FILE = "notes.json"

all_notes = []

print("Starting MIDI preprocessing...")

for filename in os.listdir(DATASET_FOLDER):

    if filename.lower().endswith((".mid", ".midi")):

        file_path = os.path.join(DATASET_FOLDER, filename)

        try:
            midi = converter.parse(file_path)

            for element in midi.flatten().notes:

                if isinstance(element, note.Note):
                    all_notes.append(str(element.pitch))

                elif isinstance(element, chord.Chord):
                    for pitch in element.pitches:
                        all_notes.append(str(pitch))

            print(f"Processed: {filename}")

        except Exception as error:
            print(f"Could not process {filename}: {error}")

with open(OUTPUT_FILE, "w") as file:
    json.dump(all_notes, file)

print("\nPreprocessing completed!")
print("Total notes extracted:", len(all_notes))
print("Saved notes to:", OUTPUT_FILE)