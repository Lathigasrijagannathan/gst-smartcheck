import streamlit as st
import pandas as pd
from gst_validator import validate_gstin

# Page configuration
st.set_page_config(
    page_title="GST SmartCheck",
    page_icon="🧾",
    layout="wide"
)

# Dashboard title
st.title("🧾 GST SmartCheck")
st.subheader("Smart GST Invoice Validation Platform")

st.write(
    "Validate GSTIN formats, calculate GST "
    "and detect duplicate invoices."
)

st.divider()

# Feature selection
option = st.selectbox(
    "Choose a feature",
    [
        "GSTIN Validation",
        "GST Calculation",
        "Duplicate Invoice Detection",
        "CSV Invoice Upload"
    ]
)

# 1. GSTIN Validation
if option == "GSTIN Validation":

    gstin = st.text_input("Enter GSTIN")

    if st.button("Validate"):
        result = validate_gstin(gstin)

        if result == "GSTIN format is valid":
            st.success(result)
        else:
            st.error(result)


# 2. GST Calculation
elif option == "GST Calculation":

    amount = st.number_input(
        "Invoice Amount",
        min_value=0.0,
        step=100.0
    )

    rate = st.selectbox(
        "GST Rate",
        [5, 12, 18, 28]
    )

    if st.button("Calculate"):

        gst = amount * rate / 100
        total = amount + gst

        st.success(f"GST Amount: ₹{gst:.2f}")
        st.info(f"Total Amount: ₹{total:.2f}")


# 3. Duplicate Invoice Detection
elif option == "Duplicate Invoice Detection":

    invoices = st.text_input(
        "Enter invoice numbers separated by commas"
    )

    if st.button("Check Duplicates"):

        numbers = [
            x.strip()
            for x in invoices.split(",")
            if x.strip()
        ]

        duplicates = list(set(
            x for x in numbers
            if numbers.count(x) > 1
        ))

        if duplicates:
            st.error(f"Duplicates found: {duplicates}")
        else:
            st.success("No duplicate invoices found!")


# 4. CSV Invoice Upload
elif option == "CSV Invoice Upload":

    uploaded_file = st.file_uploader(
        "Upload Invoice CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.write("Uploaded Invoice Data")
            st.dataframe(df)

            if "invoice_number" not in df.columns:
                st.error(
                    "CSV must contain an invoice_number column."
                )

            else:
                duplicates = df[
                    df.duplicated(
                        subset=["invoice_number"],
                        keep=False
                    )
                ]

                if not duplicates.empty:
                    st.error("Duplicate invoices found!")
                    st.dataframe(duplicates)
                else:
                    st.success(
                        "No duplicate invoices found!"
                    )

        except Exception as e:
            st.error(f"Unable to read CSV: {e}")
