import pickle
from flask import Flask, request, jsonify, render_template
import joblib
import numpy as np
from flask_cors import CORS

# Load the model
with open('./model/AL_model.pkl', 'rb') as model_file:
    model = joblib.load(model_file)

# Initialize the Flask app
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing

@app.route('/')
def index():
    # Serve an HTML page for feature input
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data sent by the frontend
        data = request.get_json()
        print(f"Received data: {data}")  # Log incoming data
        
        # Extract input values with default handling for missing or empty values
        try:
            cement = float(data.get('cement'))
            slag = float(data.get('slag'))
            flyash = float(data.get('flyash'))
            water = float(data.get('water'))
            superplasticizer = float(data.get('superplasticizer'))
            coarseaggregate = float(data.get('coarseaggregate'))
            fineaggregate = float(data.get('fineaggregate'))
            age = float(data.get('age'))
        except (TypeError, ValueError) as e:
            print(f"Input conversion error: {e}")
            return jsonify({"error": "All inputs must be valid numbers"}), 400

        # Validate that none of the inputs are zero (or you can customize this logic)
        if not all([cement, slag, flyash, water, superplasticizer, coarseaggregate, fineaggregate, age]):
            return jsonify({"error": "Missing or invalid input data. Ensure all fields are filled with valid numbers."}), 400

        # Combine the features into a numpy array
        features = np.array([cement, slag, flyash, water, superplasticizer, coarseaggregate, fineaggregate, age]).reshape(1, -1)

        # Make prediction
        prediction = model.predict(features)
        prediction_value = float(prediction[0])  # Convert float32 to Python float

        print(f"Prediction: {prediction_value}")  # Log the prediction value

        # Return the result as JSON
        return jsonify({'predicted_strength': prediction_value})

    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({"error": "An error occurred while processing the prediction."}), 500


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)