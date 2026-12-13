import pandas as pd
import joblib

INPUT_FILE = "/input/data/cicd_build_test_data.csv"
OUTPUT_FILE = "/output/predictions.csv"

model = joblib.load("/app/model.pkl")
features = list(model.feature_names_in_)

df = pd.read_csv(INPUT_FILE)
df = df.drop(columns=["build_status"], errors="ignore")
X = df[features]

df["predicted_build_status"] = model.predict(X)
df.to_csv(OUTPUT_FILE, index=False)

print("Predictions saved to", OUTPUT_FILE)
print(df["predicted_build_status"].value_counts())
