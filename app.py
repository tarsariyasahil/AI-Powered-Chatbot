import os
from flask import Flask, render_template, request, jsonify
from chatbot_nlp import chat, load_intents
from database import init_db, log_conversation, log_feedback, get_chat_history, get_stats, clear_history

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

intents_data = None


def get_intents():
    global intents_data
    if intents_data is None:
        intents_data = load_intents()
    return intents_data


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.get_json()
    user_message = data.get('message', '').strip()

    if not user_message:
        return jsonify({'error': 'Empty message'}), 400

    response_text, tag, confidence = chat(user_message, get_intents())
    confidence_val = round(confidence, 2) if confidence else 0.0
    msg_id = log_conversation(user_message, response_text, tag, confidence_val)

    return jsonify({
        'response': response_text,
        'intent': tag,
        'confidence': confidence_val,
        'message_id': msg_id
    })


@app.route('/api/feedback', methods=['POST'])
def api_feedback():
    data = request.get_json()
    message_id = data.get('message_id')
    rating = data.get('rating')

    if message_id is None or rating not in [1, -1]:
        return jsonify({'error': 'Invalid feedback data'}), 400

    log_feedback(message_id, rating)
    return jsonify({'status': 'ok'})


@app.route('/api/history', methods=['GET'])
def api_history():
    limit = request.args.get('limit', 50, type=int)
    history = get_chat_history(limit)
    return jsonify(history)


@app.route('/api/stats', methods=['GET'])
def api_stats():
    return jsonify(get_stats())


@app.route('/api/clear', methods=['POST'])
def api_clear():
    clear_history()
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    init_db()
    get_intents()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
