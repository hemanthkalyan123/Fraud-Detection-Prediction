import streamlit as st
import pandas as pd

from database.db import get_connection
from dashboard.dashboard import show_dashboard
from invoice.validator import calculate_risk
from ml.predict import predict_fraud


st.set_page_config(
    page_title="Invoice Fraud Detection",
    layout="wide"
)

menu = [
    "Dashboard",
    "Add Invoice",
    "Predict Fraud"
]

choice = st.sidebar.selectbox("Menu", menu)


if choice == "Dashboard":

    show_dashboard()


elif choice == "Add Invoice":

    st.title("Add Invoice")

    vendor = st.text_input("Vendor")

    amount = st.number_input("Amount")

    gst = st.number_input("GST")

    payment = st.selectbox(
        "Payment Status",
        ["Pending","Paid"]
    )

    if st.button("Save Invoice"):

        risk = calculate_risk(amount)

        fraud = predict_fraud(
            vendor,
            amount,
            gst,
            risk
        )

        conn = get_connection()

        cur = conn.cursor()

        sql = """
        INSERT INTO invoices
        (
        vendor,
        invoice_date,
        amount,
        gst,
        payment_status,
        duplicate_invoice,
        risk_score,
        fraud
        )

        VALUES
        (%s,CURDATE(),%s,%s,%s,%s,%s,%s)
        """

        values = (
            vendor,
            amount,
            gst,
            payment,
            "No",
            risk,
            fraud
        )

        cur.execute(sql, values)

        conn.commit()

        conn.close()

        st.success("Invoice Saved Successfully")


elif choice == "Predict Fraud":

    st.title("Fraud Prediction")

    vendor = st.text_input("Vendor Name")

    amount = st.number_input("Invoice Amount")

    gst = st.number_input("GST Amount")

    if st.button("Predict"):

        risk = calculate_risk(amount)

        result = predict_fraud(
            vendor,
            amount,
            gst,
            risk
        )

        st.subheader(result)

        st.write("Risk Score :", risk)