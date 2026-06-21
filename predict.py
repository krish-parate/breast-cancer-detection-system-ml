import joblib

model = joblib.load("model/breast_cancer_model.pkl")

def predict_cancer(features):
    prediction = model.predict([features])

    if prediction[0] == 1:
        return "Benign (Non-Cancerous)"
    else:
        return "Malignant (Cancerous)"