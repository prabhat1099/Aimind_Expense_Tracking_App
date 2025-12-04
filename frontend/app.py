import streamlit as st
import requests
from datetime import date
import pandas as pd

API_URL = "http://localhost:8000"   # your FastAPI server


# ------------------------------
# Streamlit Page Settings
# ------------------------------
st.set_page_config(
    page_title="Expense Tracking System",
    layout="wide"
)

st.markdown("<h1 style='text-align:center;'>Expense Tracking System</h1>", unsafe_allow_html=True)


# ------------------------------
# State Initialization
# ------------------------------
if "rows" not in st.session_state:
    st.session_state.rows = []       # list of expense rows
if "last_date" not in st.session_state:
    st.session_state.last_date = None


# ------------------------------
# Fetch Data from API
# ------------------------------
def fetch_expenses(selected_date):
    try:
        response = requests.get(f"{API_URL}/expenses/{selected_date}")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []


# ------------------------------
# Update Data in API
# ------------------------------
def submit_data(selected_date):
    payload = st.session_state.rows
    response = requests.post(f"{API_URL}/expenses/{selected_date}", json=payload)
    if response.status_code == 200:
        st.success("Expenses updated successfully")
    else:
        st.error("Failed to update expenses")


# ------------------------------
# Add Empty Row
# ------------------------------
def add_row():
    st.session_state.rows.append({
        "amount": 0.0,
        "category": "",
        "notes": ""
    })


# ------------------------------
# Remove Row
# ------------------------------
def remove_row(index):
    st.session_state.rows.pop(index)


# ------------------------------
# UI: Date Picker
# ------------------------------
selected_date = st.date_input("Select Date")

# If date changed, reload from API
if selected_date != st.session_state.last_date:
    st.session_state.last_date = selected_date
    data = fetch_expenses(selected_date)
    st.session_state.rows = data if data else []


# ------------------------------
# UI Form
# ------------------------------

st.subheader("Expenses")

categories = ["Rent", "Food", "Shopping", "Travel", "Bills", "Others"]

# Table Header
col1, col2, col3, col4 = st.columns([2, 2, 4, 1])
col1.markdown("**Amount**")
col2.markdown("**Category**")
col3.markdown("**Notes**")
col4.markdown("**Action**")

# Show Rows
for i, row in enumerate(st.session_state.rows):
    c1, c2, c3, c4 = st.columns([2, 2, 4, 1])

    row["amount"] = c1.number_input(
        label="Amount", key=f"amount_{i}",
        value=row["amount"],
        min_value=0.0, step=0.01
    )

    row["category"] = c2.selectbox(
        label="Category", key=f"category_{i}",
        options=categories,
        index=categories.index(row["category"]) if row["category"] in categories else 0
    )

    row["notes"] = c3.text_input(
        label="Notes", key=f"notes_{i}",
        value=row["notes"]
    )

    c4.button("–", key=f"remove_{i}", on_click=remove_row, args=(i,))


# Add Row Button
st.button("+ Add Row", on_click=add_row)



# ------------------------------
# Submit Button
# ------------------------------
st.markdown("<br>", unsafe_allow_html=True)

st.button("Submit", type="primary", on_click=submit_data, args=(selected_date,))

