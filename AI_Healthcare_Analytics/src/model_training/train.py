from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

def train_model():
    print("🤖 Training model...")
    # Example dataset (placeholder)
    X = [[0,1],[1,0],[1,1],[0,0]]
    y = [1,1,0,0]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25)
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"✅ Model trained with accuracy: {acc:.2f}")
    joblib.dump(model, "reports/results/model.pkl")
    return model
