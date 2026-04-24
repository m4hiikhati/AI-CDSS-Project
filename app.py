from flask import Flask, render_template, request

app = Flask(__name__)

disease_data = {
    "Flu": {
        "confidence": 91,
        "severity": "Moderate",
        "description": "Flu is a viral respiratory infection that may cause fever, cough, body ache, tiredness, and sore throat.",
        "treatment": "Rest, drink fluids, take doctor-advised fever medicine, and monitor symptoms.",
        "precautions": ["Wear a mask", "Avoid close contact", "Drink warm fluids", "Consult doctor if fever is high"]
    },
    "Malaria": {
        "confidence": 88,
        "severity": "High",
        "description": "Malaria is a mosquito-borne disease commonly associated with fever, chills, sweating, headache, and weakness.",
        "treatment": "Consult a doctor immediately for diagnosis and antimalarial treatment.",
        "precautions": ["Avoid mosquito bites", "Use mosquito nets", "Do not self-medicate", "Get blood test done"]
    },
    "Diabetes": {
        "confidence": 84,
        "severity": "Chronic",
        "description": "Diabetes is a long-term condition where blood sugar levels remain high due to insulin-related issues.",
        "treatment": "Maintain a healthy diet, exercise regularly, monitor sugar levels, and consult a physician.",
        "precautions": ["Avoid excess sugar", "Exercise regularly", "Monitor glucose", "Follow doctor advice"]
    },
    "Common Cold": {
        "confidence": 79,
        "severity": "Mild",
        "description": "Common cold is a mild viral infection affecting the nose and throat, usually causing sneezing, cough, and runny nose.",
        "treatment": "Take rest, drink warm fluids, use steam inhalation, and consult a doctor if symptoms persist.",
        "precautions": ["Rest well", "Stay hydrated", "Use tissues", "Avoid cold drinks"]
    },
    "Migraine": {
        "confidence": 82,
        "severity": "Moderate",
        "description": "Migraine causes repeated headaches, often with nausea, light sensitivity, and one-sided head pain.",
        "treatment": "Rest in a dark room, avoid triggers, stay hydrated, and consult a doctor for proper medication.",
        "precautions": ["Avoid bright light", "Sleep properly", "Reduce stress", "Track headache triggers"]
    }
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    symptoms = ""

    if request.method == "POST":
        symptoms = request.form.get("symptoms", "").lower().strip()

        if symptoms:
            if "fever" in symptoms and "chills" in symptoms:
                disease = "Malaria"
            elif "fever" in symptoms and ("cough" in symptoms or "body ache" in symptoms):
                disease = "Flu"
            elif "thirst" in symptoms or "frequent urination" in symptoms or "sugar" in symptoms:
                disease = "Diabetes"
            elif "headache" in symptoms and ("nausea" in symptoms or "light" in symptoms):
                disease = "Migraine"
            elif "sneezing" in symptoms or "runny nose" in symptoms or "cold" in symptoms:
                disease = "Common Cold"
            else:
                disease = "Common Cold"

            result = disease_data[disease]
            result["name"] = disease

    return render_template("index.html", result=result, symptoms=symptoms)

if __name__ == "__main__":
    app.run(debug=True)
    
