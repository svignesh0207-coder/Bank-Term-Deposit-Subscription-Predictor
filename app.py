from flask import Flask, render_template, request
import joblib
import pandas as pd
import numpy as np
import os
print("Templates folder exists:", os.path.exists('templates'))
print("index.html exists:", os.path.exists('templates/index.html'))

app = Flask(__name__)

# Load the saved preprocessor and model
preprocessor = joblib.load('preprocessor.pkl')
model = joblib.load('xgboost_model.pkl')

# Define the features (based on bank marketing dataset; adjust if yours differ)
numerical_features = ['age', 'balance', 'day', 'duration', 'campaign', 'pdays', 'previous']
categorical_features = ['job', 'marital', 'education', 'default', 'housing', 'loan', 'contact', 'month', 'poutcome']

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    probability = None
    
    if request.method == 'POST':
        # Get form data
        data = {
            'age': int(request.form['age']),
            'job': request.form['job'],
            'marital': request.form['marital'],
            'education': request.form['education'],
            'default': request.form['default'],
            'balance': float(request.form['balance']),
            'housing': request.form['housing'],
            'loan': request.form['loan'],
            'contact': request.form['contact'],
            'day': int(request.form['day']),
            'month': request.form['month'],
            'duration': int(request.form['duration']),
            'campaign': int(request.form['campaign']),
            'pdays': int(request.form['pdays']),
            'previous': int(request.form['previous']),
            'poutcome': request.form['poutcome']
        }
        
        # Convert to DataFrame (model expects this format)
        input_df = pd.DataFrame([data])
        
        # Preprocess the input
        processed_input = preprocessor.transform(input_df)
        
        # Make prediction
        pred = model.predict(processed_input)[0]
        prob = model.predict_proba(processed_input)[0][1]  # Probability of 'yes' (class 1)
        
        prediction = 'Yes' if pred == 1 else 'No'
        probability = f"{prob * 100:.2f}%"
    
    return render_template('index.html', prediction=prediction, probability=probability)

if __name__ == '__main__':
    app.run(debug=True)
 