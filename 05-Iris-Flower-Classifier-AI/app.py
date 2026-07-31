from flask import Flask, request, jsonify, render_template
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("iris_model.pkl")

# Class names (lowercase to match image filenames)
classes = ["setosa", "versicolor", "virginica"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        features = [[
            float(data["sepal_length"]),
            float(data["sepal_width"]),
            float(data["petal_length"]),
            float(data["petal_width"])
        ]]

        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        confidence = round(max(probabilities) * 100, 2)

        return jsonify({
            "success": True,
            "class": classes[prediction],
            "confidence": confidence,
            "probabilities": {
                "setosa": round(probabilities[0] * 100, 2),
                "versicolor": round(probabilities[1] * 100, 2),
                "virginica": round(probabilities[2] * 100, 2)
            }
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)