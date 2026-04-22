import json
import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import random
import string
import os

stemmer = PorterStemmer()
STOP_WORDS = set(stopwords.words('english'))
PUNCTUATION = set(string.punctuation)

INTENTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'intents.json')

_nltk_downloaded = False


def _ensure_nltk_data():
    global _nltk_downloaded
    if not _nltk_downloaded:
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)
        nltk.download('stopwords', quiet=True)
        _nltk_downloaded = True


def load_intents(path=INTENTS_PATH):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)['intents']


def preprocess_text(text):
    _ensure_nltk_data()
    text = text.lower().strip()
    tokens = word_tokenize(text)
    tokens = [t for t in tokens if t not in PUNCTUATION]
    tokens = [stemmer.stem(t) for t in tokens if t not in STOP_WORDS and t not in PUNCTUATION]
    return tokens


def get_intent(user_input, intents):
    tokens = preprocess_text(user_input)
    if not tokens:
        return None, 0.0

    best_tag = None
    best_score = 0.0

    for intent in intents:
        patterns_stemmed = []
        for pattern in intent['patterns']:
            pattern_tokens = preprocess_text(pattern)
            patterns_stemmed.extend(pattern_tokens)

        matches = sum(1 for t in tokens if t in patterns_stemmed)
        score = matches / len(tokens) if tokens else 0

        if score > best_score:
            best_score = score
            best_tag = intent['tag']

    if best_score < 0.3:
        return None, best_score

    return best_tag, best_score


def get_response(tag, intents):
    for intent in intents:
        if intent['tag'] == tag:
            return random.choice(intent['responses'])
    return None


def chat(user_input, intents=None):
    if intents is None:
        intents = load_intents()

    tag, confidence = get_intent(user_input, intents)

    if tag:
        response = get_response(tag, intents)
        return response, tag, confidence

    fallback = (
        "I'm not sure I understand that. Could you rephrase your question? "
        "You can ask me about business hours, shipping, returns, payments, and more!"
    )
    return fallback, None, 0.0


if __name__ == '__main__':
    intents_data = load_intents()
    print("AI Chatbot (type 'quit' to exit)")
    print("-" * 40)
    while True:
        user_msg = input("You: ")
        if user_msg.lower() in ['quit', 'exit']:
            print("Bot: Goodbye!")
            break
        reply, tag, conf = chat(user_msg, intents_data)
        print(f"Bot: {reply}  [Intent: {tag}, Confidence: {conf:.2f}]")
