import pandas as pd


def load_invoice_data():

    return pd.read_csv("dataset/fraud_dataset.csv")


def search_invoice(vendor):

    data = load_invoice_data()

    result = data[data["Vendor"] == vendor]

    return result