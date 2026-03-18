from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Load model and encoders
model = pickle.load(open("../model/job_model.pkl", "rb"))
le_degree = pickle.load(open("../model/le_degree.pkl", "rb"))
le_specialization = pickle.load(open("../model/le_specialization.pkl", "rb"))
le_jobrole = pickle.load(open("../model/le_jobrole.pkl", "rb"))

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    degree = le_degree.transform([data["degree"]])[0]
    specialization = le_specialization.transform([data["specialization"]])[0]
    cgpa = data["cgpa"]

    prediction = model.predict([[degree, specialization, cgpa]])[0]

    job = le_jobrole.inverse_transform([prediction])[0]

    return jsonify({"message": job})


if __name__ == "__main__":
    app.run(debug=True)