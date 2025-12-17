from flask import Flask, render_template, jsonify
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM
import random

app = Flask(__name__)

# Dummy Data Generation
def generate_dummy_data():
    # Generate sine wave data as "stock prices"
    x = np.linspace(0, 100, 1000)
    y = np.sin(x) + np.random.normal(0, 0.1, 1000)
    return y

# Build a simple Neural Network
def build_model():
    model = Sequential([
        Dense(64, activation='relu', input_shape=(10,)),
        Dense(32, activation='relu'),
        Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse')
    return model

data = generate_dummy_data()
model = build_model()


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict')
def predict():
    recent_data = np.random.rand(1, 10) 
    prediction = model.predict(recent_data)
    
    future_days = [f"Day {i+1}" for i in range(7)]
    predicted_prices = [float(prediction[0][0] + random.uniform(-0.5, 0.5)) for _ in range(7)]
    
    return jsonify({
        'days': future_days,
        'prices': predicted_prices
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)
