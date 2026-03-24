import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib

def train_model():
    # Load dataset
    df = pd.read_csv("data/phishing_emails.csv")

    X = df["text"].astype(str)
    y = df["label"]

    # Vectorization
    vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)
    X_vec = vectorizer.fit_transform(X)

    # Train-test split (balanced)
    X_train, X_test, y_train, y_test = train_test_split(
        X_vec,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    # Train model
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    # Evaluation
    y_pred = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred, zero_division=0))

    # Save model and vectorizer
    joblib.dump(model, "ml_classifier/phishing_model.pkl")
    joblib.dump(vectorizer, "ml_classifier/vectorizer.pkl")

if __name__ == "__main__":
    train_model()
