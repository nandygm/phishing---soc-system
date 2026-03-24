import joblib

def load_model():
    model = joblib.load("ml_classifier/phishing_model.pkl")
    vectorizer = joblib.load("ml_classifier/vectorizer.pkl")
    return model, vectorizer

def predict_email(email_text):
    model, vectorizer = load_model()
    email_vec = vectorizer.transform([email_text])
    prediction = model.predict(email_vec)[0]
    return prediction

if __name__ == "__main__":
    test_email = "Urgent! Verify your account by clicking this link."
    result = predict_email(test_email)

    if result == 1:
        print("Prediction: PHISHING")
    else:
        print("Prediction: LEGITIMATE")
