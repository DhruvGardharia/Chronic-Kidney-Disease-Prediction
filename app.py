from flask import Flask, render_template, request, jsonify
import numpy as np
import pickle
import os


app = Flask(__name__)
model = pickle.load(open('Kidney.pkl', 'rb'))

# Load model accuracy with debugging
model_accuracy = 0.0
try:
    if os.path.exists('model_accuracy.pkl'):
        model_accuracy = pickle.load(open('model_accuracy.pkl', 'rb'))
        # Convert numpy float to Python float
        model_accuracy = float(model_accuracy)
        print(f"✅ Model accuracy loaded: {model_accuracy * 100:.2f}%")
    else:
        print("⚠️ model_accuracy.pkl not found")
except Exception as e:
    print(f"❌ Error loading accuracy: {e}")
    model_accuracy = 0.0

@app.route('/',methods=['GET'])
def Home():
    return render_template('index.html', model_accuracy=model_accuracy)

@app.route('/get-accuracy', methods=['GET'])
def get_accuracy():
    accuracy_percentage = round(model_accuracy * 100, 2)
    print(f"📊 Accuracy endpoint called - Returning: {accuracy_percentage}%")
    return jsonify({
        'accuracy': accuracy_percentage,
        'message': f'Model Accuracy: {accuracy_percentage}%',
        'raw_accuracy': model_accuracy
    })

@app.route("/predict", methods=['POST'])
def predict():
    if request.method == 'POST':
        sg = float(request.form['sg'])
        htn = float(request.form['htn'])
        hemo = float(request.form['hemo'])
        dm = float(request.form['dm'])
        al = float(request.form['al'])
        appet = float(request.form['appet'])
        rc = float(request.form['rc'])
        pc = float(request.form['pc'])

        values = np.array([[sg, htn, hemo, dm, al, appet, rc, pc]])
        prediction = model.predict(values)
        prediction_value = int(prediction[0])
        
        # Get probability scores
        probabilities = model.predict_proba(values)
        # probabilities[0][0] = probability of healthy (0)
        # probabilities[0][1] = probability of disease (1)
        healthy_percentage = round(probabilities[0][0] * 100, 2)
        disease_percentage = round(probabilities[0][1] * 100, 2)

        return render_template('result.html', prediction=prediction_value, disease_percentage=disease_percentage, healthy_percentage=healthy_percentage)


if __name__ == "__main__":
    app.run(debug=True)

