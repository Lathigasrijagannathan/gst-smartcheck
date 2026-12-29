GST SmartCheck – GST Invoice Validation and Error Detection Platform for Small Businesses

Project Overview

GST SmartCheck is a Python-based invoice validation and error detection platform designed to help small businesses and accountants check invoice information, calculate GST, and identify duplicate invoices.

The project provides a simple Streamlit dashboard for invoice checking and reporting.

Features

- GSTIN Format Validation
- GST Calculation
- Duplicate Invoice Detection
- CSV Invoice Upload
- Invalid Invoice Data Detection
- Automatic GST Amount Calculation
- Automatic Total Amount Calculation
- Processed Invoice Report Download

Technologies Used

- Python
- Streamlit
- Pandas
- Regular Expressions

Project Structure

- "app.py" – Main application
- "dashboard.py" – Streamlit dashboard
- "gst_validator.py" – GSTIN format validation
- "tax_checker.py" – GST calculation
- "duplicate_checker.py" – Duplicate invoice detection

How to Run the Project

1. Clone the repository.
2. Install the required libraries.
3. Run the dashboard.

pip install streamlit pandas
python -m streamlit run dashboard.py

Testing

The project has been tested for:

- Valid and invalid GSTIN formats
- GST amount and total calculations
- Duplicate invoice detection
- CSV invoice upload
- Invalid amount data detection
- Processed invoice report generation

Project Status

Working prototype. GSTIN validation checks the format only and does not verify registration status through the official GST portal.

Future Improvements

- Integration with official GST verification services, where permitted.
- Advanced invoice error detection.
- User authentication.
- Improved invoice reporting and analytics.

Author

Lathika Sri

B.E. Computer Science and Engineering
