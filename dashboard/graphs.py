import matplotlib.pyplot as plt
import pandas as pd


def amount_graph(data):

    plt.figure(figsize=(8,5))
    plt.bar(data["Vendor"], data["Amount"])

    plt.title("Invoice Amount by Vendor")
    plt.xlabel("Vendor")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)

    plt.tight_layout()

    return plt


def fraud_graph(data):

    fraud = data["Fraud"].value_counts()

    plt.figure(figsize=(5,5))
    plt.pie(
        fraud,
        labels=fraud.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Fraud Distribution")

    return plt