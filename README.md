# Language Translation Tool

A simple web app to translate text between languages, built with Streamlit.

## Features
- Enter text and select source & target language
- Translation powered by Google Translate (via `deep-translator`, no API key required)
- Copy translated text with one click
- Optional text-to-speech playback of the translation

## Tech Stack
- Python
- Streamlit (UI)
- deep-translator (translation)
- gTTS (text-to-speech)

## Setup

1. Clone the repository
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Run the app
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## How it works
1. Enter the text you want to translate
2. Select the source language (or leave as "auto" to auto-detect)
3. Select the target language
4. Click **Translate**
5. Click **Listen to translation** to hear the translated text
