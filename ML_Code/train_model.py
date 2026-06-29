import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
data = pd.read_csv("dataset/fraud_dataset.csv")

# Encode Vendor
encoder = LabelEncoder()
data["Vendor"] = encoder.fit_transform(data["Vendor"])

# Encode Fraud Label
data["Fraud"] = data["Fraud"].map({"No": 0, "Yes": 1})

# Features and Target
X = data[["Vendor", "Amount", "GST", "Risk_Score"]]
y = data["Fraud"]

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# Save Model
with open("ml/model.pkl", "wb") as file:
    pickle.dump(model, file)

# Save Encoder
with open("ml/encoder.pkl", "wb") as file:
    pickle.dump(encoder, file)

print("Model Trained Successfully!")