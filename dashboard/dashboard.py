import streamlit as st
import pandas as pd

from dashboard.graphs import amount_graph
from dashboard.graphs import fraud_graph


def show_dashboard():

    data = pd.read_csv("dataset/fraud_dataset.csv")

    st.title("📄 Intelligent Invoice Processing & Fraud Detection")

    st.subheader("Invoice Records")

    st.dataframe(data)

    st.metric("Total Invoices", len(data))

    st.metric(
        "Fraud Cases",
        len(data[data["Fraud"]=="Yes"])
    )

    st.subheader("Invoice Amount Analysis")

    fig = amount_graph(data)

    st.pyplot(fig)

    st.subheader("Fraud Analysis")

    fig = fraud_graph(data)

    st.pyplot(fig)