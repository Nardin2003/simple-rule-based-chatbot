import json
import random

def load_intents(path: str = "intents.json"):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["intents"]

def find_best_intent(user_input: str, intents):
    """Very simple matching: if a pattern word is contained in the user input."""
    user_input = user_input.lower()
    best_tag = None

    for intent in intents:
        for pattern in intent.get("patterns", []):
            if pattern.lower() in user_input:
                return intent  # return the first matching intent

    # if nothing matched, return fallback
    for intent in intents:
        if intent.get("tag") == "fallback":
            return intent

    return None

def get_response(user_input: str, intents):
    intent = find_best_intent(user_input, intents)
    if not intent:
        return "I'm not sure I understand."
    responses = intent.get("responses", [])
    if not responses:
        return "I'm not sure I understand."
    return random.choice(responses)

def main():
    print("Simple Rule-Based Chatbot")
    print("Type 'quit' to exit.\n")

    intents = load_intents()

    while True:
        user_input = input("You: ")
        if user_input.lower() in {"quit", "exit", "bye"}:
            print("Bot: Goodbye!")
            break

        reply = get_response(user_input, intents)
        print("Bot:", reply)

if __name__ == "__main__":
    main()
