import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df = pd.read_csv("cicd_build_training_dataset.csv")
target = "build_status"
features = ["changed_files", "build_duration", "previous_test_failures",
            "dependency_changes", "previous_build_errors"]

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("Accuracy:", round(accuracy_score(y_test, model.predict(X_test)), 3))

model.fit(X, y)
joblib.dump(model, "model.pkl")
print("model.pkl saved")
