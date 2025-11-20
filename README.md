# Simple Rule-Based Chatbot

This project is a very simple rule-based chatbot implemented in Python. The bot chooses a response by matching
keywords from the user input with patterns defined in an `intents.json` file.

It is suitable as an introductory NLP / AI project and can be extended later with machine learning or deep learning models.

## Project Structure

- `chatbot.py` – main Python script that runs the chatbot in the terminal.
- `intents.json` – list of intents, patterns, and responses.
- `requirements.txt` – Python dependencies (minimal).

## How It Works

1. The chatbot loads `intents.json`.
2. For each user message, it looks for patterns that appear in the text.
3. When it finds a matching intent, it randomly selects one of the predefined responses.
4. If nothing matches, it uses the `fallback` intent.

## How to Run

1. Create and activate a virtual environment (optional).
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the chatbot:

   ```bash
   python chatbot.py
   ```

4. Type messages such as `hi`, `thank you`, `payment`, etc.
   Type `quit` to exit.

## Possible Extensions

- Add more intents and responses.
- Improve matching using NLP techniques (tokenization, stemming, etc.).
- Replace rule-based logic with a trained ML/NLP model.
