from flask import Flask, render_template, request, jsonify, session
from modules.brain import JarvisBrain
from modules.memory import JarvisMemory
from modules.utils import generate_session_secret, format_response

app = Flask(__name__)
app.secret_key = generate_session_secret()

brain = JarvisBrain()
memory = JarvisMemory()

@app.route('/')
def index():
    session['uuid'] = generate_session_secret()
    memory.clear_history(session['uuid'])
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    user_uuid = session.get('uuid')

    if not user_uuid:
        user_uuid = generate_session_secret()
        session['uuid'] = user_uuid

    history = memory.get_history(user_uuid)
    
    response_text, new_history = brain.generate_response(user_input, history)
    
    memory.update_history(user_uuid, new_history)
    
    formatted_response = format_response(response_text)
    
    return jsonify({'response': formatted_response, 'sender': 'bot'})

if __name__ == '__main__':
    app.run(debug=True, port=5004)
