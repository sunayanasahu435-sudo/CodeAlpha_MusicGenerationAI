# 🎵 AI Music Generation Using LSTM

## Project Overview
This project uses Artificial Intelligence and Deep Learning to generate new musical compositions automatically.

An LSTM (Long Short-Term Memory) neural network learns musical patterns from classical MIDI files and generates new sequences of notes.

## Features
- Classical MIDI music dataset.
- MIDI preprocessing using Music21.
- Musical note extraction and sequence preparation.
- LSTM-based deep learning model.
- Automatic music generation.
- Generated music saved in MIDI format.
- Audio export using MuseScore Studio.

## Technologies Used
- Python
- TensorFlow and Keras
- LSTM Neural Networks
- Music21
- NumPy
- MuseScore Studio

## Project Structure

```text
CodeAlpha_MusicGenerationAI/
│
├── dataset/
├── generated/
│   ├── generated_music.mid
│   └── AI_Generated_Music.wav
│
├── model/
│   ├── music_model.keras
│   └── vocabulary.json
│
├── preprocess.py
├── train_model.py
├── generate_music.py
└── requirements.txt
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

### Step 1: Preprocess MIDI files

```bash
python preprocess.py
```

### Step 2: Train the LSTM model

```bash
python train_model.py
```

### Step 3: Generate new music

```bash
python generate_music.py
```

The generated MIDI file will be saved inside the `generated` folder.

## Output

The project generates a new musical composition using the trained LSTM model.

The MIDI file can be opened and played using MuseScore Studio. It can also be exported as an audio file.

## Internship Project

Developed as part of the CodeAlpha Artificial Intelligence Internship.

**Project:** Music Generation with AI