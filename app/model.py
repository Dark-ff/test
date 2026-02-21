import pandas as pd
from sklearn.ensemble import IsolationForest
import pickle
import os

MODEL_PATH = "app/isolation_model.pkl"

def load_data():
    df = pd.read_csv("data/creditcard.csv")
    return df

def select_features(df):
    features = df[["Amount", "V14", "V12", "V10", "V17"]]
    return features

def train_model(X):
    model = IsolationForest(
        n_estimators=100,
        contamination=0.02,
        random_state=42
    )
    model.fit(X)
    return model

def save_model(model):
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

def load_model():
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, "rb") as f:
            model = pickle.load(f)
        return model
    return None

def predict_transaction(transaction_data):
    model = load_model()
    if model is None:
        raise Exception("Model not trained yet.")

    prediction = model.predict([transaction_data])
    return int(prediction[0])

if __name__ == "__main__":
    df = load_data()
    X = select_features(df)
    model = train_model(X)
    save_model(model)
    print("Model trained and saved successfully.")

    # Test prediction using first row
    sample = X.iloc[0].tolist()
    result = predict_transaction(sample)
    print("Prediction for first transaction:", result)