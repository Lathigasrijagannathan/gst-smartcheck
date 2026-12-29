import streamlit as st
import pandas as pd
from gst_validator import validate_gstin

st.set_page_config(
    page_title="GST SmartCheck",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 GST SmartCheck")
st.subheader("Smart GST Invoice Validation Platform")

st.write(
    "A simple invoice checking tool for GSTIN format, "
    "GST calculation and duplicate invoice detection."
)

st.divider()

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

    if st.button("Validate GSTIN"):
        result = validate_gstin(gstin.strip().upper())

        if result == "GSTIN format is valid":
            st.success(result)
        else:
            st.error(result)


# 2. GST Calculation
elif option == "GST Calculation":

    amount = st.number_input(
        "Invoice Amount (₹)",
        min_value=0.0,
        step=100.0
    )

    rate = st.selectbox(
        "GST Rate (%)",
        [5, 12, 18, 28]
    )

    if st.button("Calculate GST"):
        gst_amount = amount * rate / 100
        total_amount = amount + gst_amount

        st.metric("GST Amount", f"₹{gst_amount:.2f}")
        st.metric("Total Amount", f"₹{total_amount:.2f}")


# 3. Manual Duplicate Invoice Detection
elif option == "Duplicate Invoice Detection":

    invoices = st.text_input(
        "Enter invoice numbers separated by commas"
    )

    if st.button("Check Duplicates"):

        numbers = [
            item.strip()
            for item in invoices.split(",")
            if item.strip()
        ]

        duplicates = sorted({
            item for item in numbers
            if numbers.count(item) > 1
        })

        if duplicates:
            st.error("Duplicate invoices found!")
            st.write(duplicates)
        else:
            st.success("No duplicate invoices found!")


# 4. CSV Invoice Upload and Validation
elif option == "CSV Invoice Upload":

    uploaded_file = st.file_uploader(
        "Upload your invoice CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        try:
            df = pd.read_csv(uploaded_file)

            st.subheader("Uploaded Invoice Data")
            st.dataframe(df, use_container_width=True)

            required_columns = [
                "invoice_number",
                "customer_name",
                "amount",
                "gst_rate"
            ]

            missing_columns = [
                column for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                st.error(
                    "Missing required columns: "
                    + ", ".join(missing_columns)
                )

            else:
                df["amount"] = pd.to_numeric(
                    df["amount"], errors="coerce"
                )

                df["gst_rate"] = pd.to_numeric(
                    df["gst_rate"], errors="coerce"
                )

                invalid_rows = df[
                    df["amount"].isna()
                    | df["gst_rate"].isna()
                    | (df["amount"] < 0)
                    | (~df["gst_rate"].isin([5, 12, 18, 28]))
                ]

                if not invalid_rows.empty:
                    st.warning("Some rows contain invalid invoice values.")
                    st.dataframe(invalid_rows)

                valid_df = df.drop(invalid_rows.index).copy()

                # Duplicate invoice detection
                valid_df["invoice_number"] = (
                    valid_df["invoice_number"].astype(str).str.strip()
                )

                duplicates = valid_df[
                    valid_df.duplicated(
                        subset=["invoice_number"],
                        keep=False
                    )
                ]

                st.subheader("Duplicate Invoice Report")

                if not duplicates.empty:
                    st.error("Duplicate invoices found!")
                    st.dataframe(duplicates)
                else:
                    st.success("No duplicate invoices found!")

                # Automatic GST calculation
                valid_df["gst_amount"] = (
                    valid_df["amount"] * valid_df["gst_rate"] / 100
                )

                valid_df["total_amount"] = (
                    valid_df["amount"] + valid_df["gst_amount"]
                )

                st.subheader("Invoice Calculation Report")

                st.dataframe(
                    valid_df,
                    use_container_width=True
                )

                st.metric(
                    "Total Invoice Amount",
                    f"₹{valid_df['amount'].sum():.2f}"
                )

                st.metric(
                    "Total GST Amount",
                    f"₹{valid_df['gst_amount'].sum():.2f}"
                )

                st.metric(
                    "Grand Total",
                    f"₹{valid_df['total_amount'].sum():.2f}"
                )

                # Download processed report
                csv_data = valid_df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="Download Processed Invoice Report",
                    data=csv_data,
                    file_name="processed_invoices.csv",
                    mime="text/csv"
                )

        except Exception as error:
            st.error(f"Unable to process CSV: {error}")
