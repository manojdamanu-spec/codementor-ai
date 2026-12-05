# CodeMentor AI

A simple AI chatbot for coding practice, built with Flask and the Google Gemini API. It has three modes:

- **Mock Interview**: asks one Data Structures & Algorithms question at a time, waits for your approach, then gives hints and reviews time/space complexity.
- **Debug Code**: paste code or an error message and get the root cause, a corrected code block and a short explanation.
- **Explain Concept**: learn programming concepts with everyday analogies, a short code example and Big-O complexity.

## Features

- Dark, responsive chat interface
- Markdown rendering with code blocks and a Copy button
- Typing indicator, Enter to send, Shift+Enter for a new line
- Clear error messages in the chat if something goes wrong
- API key kept out of the code (loaded from a `.env` file)

## Tech Stack

- Python, Flask
- Google Gemini API (`google-genai`)
- HTML, CSS and vanilla JavaScript

## Project Structure

```
codementor-ai/
├── app.py
├── templates/
│   └── index.html
├── .env            (you create this, never commit it)
├── .gitignore
└── README.md
```

## Setup

1. **Clone the repository**
   ```
   git clone https://github.com/YOUR_USERNAME/codementor-ai.git
   cd codementor-ai
   ```

2. **Install dependencies**
   ```
   python -m pip install flask google-genai
   ```

3. **Get a Gemini API key** for free at https://aistudio.google.com/apikey

4. **Create a `.env` file** in the project folder (next to `app.py`):
   ```
   GEMINI_API_KEY=your_key_here
   ```
   Optional: choose a different model with `GEMINI_MODEL=model-name-here`.

5. **Run the app**
   ```
   python app.py
   ```
   Then open http://127.0.0.1:5000 in your browser.

## Troubleshooting

| Problem | Fix |
|---|---|
| `TemplateNotFound: index.html` | Put `index.html` inside a folder named `templates` next to `app.py`. |
| `API key not found` | Check the `.env` file is next to `app.py`, then restart the server. |
| `404 NOT_FOUND` for the model | Set `GEMINI_MODEL` in `.env` to a currently available model. |
| `pip.exe` blocked | Use `python -m pip install ...` instead. |

## Security

Never upload your `.env` file or share your API key. The `.gitignore` in this project excludes it. If a key is ever exposed, delete it in Google AI Studio and create a new one.

## Author

Manoj D A
