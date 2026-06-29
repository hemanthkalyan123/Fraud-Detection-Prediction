import pickle
import pandas as pd

# Load Model
with open("ml/model.pkl", "rb") as file:
    model = pickle.load(file)

# Load Encoder
with open("ml/encoder.pkl", "rb") as file:
    encoder = pickle.load(file)


def predict_fraud(vendor, amount, gst, risk_score):

    vendor = encoder.transform([vendor])[0]

    data = pd.DataFrame(
        [[vendor, amount, gst, risk_score]],
        columns=["Vendor", "Amount", "GST", "Risk_Score"]
    )

    prediction = model.predict(data)[0]

    if prediction == 1:
        return "Fraud Invoice"
    else:
        return "Safe Invoice"