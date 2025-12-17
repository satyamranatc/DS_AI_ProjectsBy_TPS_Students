from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

try:
    generator = pipeline('text-generation', model='gpt2')
except Exception as e:
    print(f"Error loading model: {e}")
    generator = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    if not generator:
        return jsonify({'error': 'Model not loaded correctly.'}), 500

    data = request.json
    prompt = data.get('prompt', '')
    max_length = data.get('max_length', 100)
    
    if not prompt:
        return jsonify({'error': 'No prompt provided'}), 400

    results = generator(prompt, max_length=max_length, num_return_sequences=1)
    generated_text = results[0]['generated_text']
    
    return jsonify({'text': generated_text})

if __name__ == '__main__':
    app.run(debug=True, port=5003)
