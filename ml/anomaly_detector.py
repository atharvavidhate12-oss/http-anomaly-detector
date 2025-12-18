import pickle
from ml.feature_extractor import extract_features

with open("ml/anomaly_model.pkl", "rb") as f:
    model = pickle.load(f)

def ml_detect(logs):
    X = extract_features(logs)
    predictions = model.predict(X)

    results = []
    for log, pred in zip(logs, predictions):
        if pred == -1:
            results.append(log)

    return results
