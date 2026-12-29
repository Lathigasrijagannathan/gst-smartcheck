import streamlit as st

st.set_page_config(
    page_title="GST SmartCheck",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 GST SmartCheck")
st.subheader("Smart GST Invoice Validation Platform")

st.write(
    "Validate GSTIN, calculate GST "
    "and detect duplicate invoices."
)

st.divider()

option = st.selectbox(
    "Choose a feature",
    [
        "GSTIN Validation",
        "GST Calculation",
        "Duplicate Invoice Detection"
    ]
)

if option == "GSTIN Validation":
    gstin = st.text_input("Enter GSTIN")

    if st.button("Validate"):
        if len(gstin) == 15:
            st.success("GSTIN format length is valid")
        else:
            st.error("Invalid GSTIN length")

elif option == "GST Calculation":
    amount = st.number_input("Invoice Amount", min_value=0.0)
    rate = st.selectbox("GST Rate", [5, 12, 18, 28])

    if st.button("Calculate"):
        gst = amount * rate / 100
        st.success(f"GST Amount: ₹{gst:.2f}")
        st.info(f"Total Amount: ₹{amount + gst:.2f}")

elif option == "Duplicate Invoice Detection":
    invoices = st.text_input(
        "Enter invoice numbers separated by commas"
    )

    if st.button("Check Duplicates"):
        numbers = [x.strip() for x in invoices.split(",")]
        duplicates = list(set(
            x for x in numbers
            if numbers.count(x) > 1
        ))

        if duplicates:
            st.error(f"Duplicates found: {duplicates}")
        else:
            st.success("No duplicates found")
