from flask import Flask, render_template, request, jsonify
import joblib
import os

app = Flask(__name__)

MODEL_PATH = os.path.join("model", "model.pkl")
VECTORIZER_PATH = os.path.join("model", "vectorizer.pkl")

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    news_text = data.get("text", "")

    if not news_text.strip():
        return jsonify({"error": "Empty input"}), 400

    transformed_text = vectorizer.transform([news_text])
    
    # Get probability for "Real" class (assuming class 0 = Real)
    prob_real = model.predict_proba(transformed_text)[0][0]

    # Apply threshold: <0.5 -> Fake, >=0.5 -> Real
    if prob_real >= 0.5:
        result = "Real"
        color = "green"
        confidence = round(prob_real*100, 2)
    else:
        result = "Fake"
        color = "red"
        confidence = round((1-prob_real)*100, 2)

    return jsonify({"result": result, "color": color, "confidence": confidence})

if __name__ == "__main__":
    app.run(debug=True)
