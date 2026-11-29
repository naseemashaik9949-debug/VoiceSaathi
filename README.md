
# 🎤 VoiceSaathi – Speak Your Way to a Job

VoiceSaathi is a voice-based interview practice assistant designed to help students and fresh graduates improve their interview communication and confidence.

## Problem

Many students struggle with interview preparation because they lack opportunities to practise speaking answers and receive feedback.

## Solution

VoiceSaathi allows users to practise interview questions by speaking into a microphone. It converts spoken answers into text and provides basic feedback, a score, improvement suggestions, and sample answers.

## Features

- Choose an interview role.
- Practise questions for different job roles.
- Listen to interview questions using text-to-speech.
- Record answers using a microphone.
- Convert speech into text.
- Receive an answer score and feedback.
- View suggestions and sample answers.

## Technology Stack

- Python
- Streamlit
- SpeechRecognition
- Google Speech Recognition service
- Browser Speech Synthesis API

## Run Locally

1. Install Python.
2. Clone this repository.
3. Open the project folder in a terminal.
4. Install dependencies:

   `pip install -r requirements.txt`

5. Run the application:

   `streamlit run app.py`

## Run with Docker

Build the Docker image:

`docker build -t voicesaathi .`

Run the container:

`docker run -p 8501:8501 voicesaathi`

Open `http://localhost:8501` in your browser.

## Privacy Note

VoiceSaathi uses Google's online speech recognition service to convert recorded audio into text. An internet connection is required for speech recognition.

## Project Goal

To make interview practice more accessible, interactive, and confidence-building for students and fresh graduates.
