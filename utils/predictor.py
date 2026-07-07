import joblib
import numpy as np

# -------------------------------
# Load Model & Vectorizer
# -------------------------------
model = joblib.load("models/spam_model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")


# -------------------------------
# Prediction Function
# -------------------------------
def predict_email(message):
    """
    Predict whether a message is Spam or Ham.

    Returns:
        prediction (str): "Spam" or "Ham"
        confidence (float): Confidence percentage
        spam_prob (float): Spam probability
        ham_prob (float): Ham probability
    """

    vector = vectorizer.transform([message])

    prediction = model.predict(vector)[0]

    probability = model.predict_proba(vector)[0]

    confidence = float(round(np.max(probability) * 100, 2))

    spam_probability = float(round(probability[1] * 100, 2))

    ham_probability = float(round(probability[0] * 100, 2))

    if prediction == 1:
        result = "Spam"
    else:
        result = "Ham"

    return (
        result,
        confidence,
        spam_probability,
        ham_probability
    )