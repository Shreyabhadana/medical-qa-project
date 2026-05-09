from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load Dataset
data = pd.read_csv("medical_data.csv")

print("Medical Dataset Loaded")


# Disease Prediction Function
def predict_disease(symptoms):

    symptoms = symptoms.lower()

    if "fever" in symptoms and "rash" in symptoms:
        return "Dengue", "General Physician"

    elif "fever" in symptoms and "cough" in symptoms:
        return "Flu", "General Physician"

    elif "chest pain" in symptoms:
        return "Heart Disease", "Cardiologist"

    elif "breathing" in symptoms:
        return "Asthma", "Pulmonologist"

    elif "headache" in symptoms and "vomiting" in symptoms:
        return "Migraine", "Neurologist"

    else:
        return "No major disease detected", "Consult General Physician if symptoms continue"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    user_question = request.json["message"].lower()

    answer = ""

    # Search dataset answers
    for index, row in data.iterrows():

        question = str(row["question"]).lower()

        if user_question in question or question in user_question:

            answer = row["answer"]
            break

    # Disease prediction
    disease, doctor = predict_disease(user_question)

    final_answer = f"""
{answer}

Possible Disease: {disease}

Recommended Doctor: {doctor}
"""

    return jsonify({
        "answer": final_answer
    })


if __name__ == "__main__":
    app.run(debug=True)
