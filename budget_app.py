
import streamlit as st

st.title("Daily Budget Tracker")
st.caption("Track and manage your daily expenses.")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

# ---------------- Sidebar ----------------
with st.sidebar:
    st.header("Add New Expense")

    expense_name = st.text_input("Expense Name")

    amount = st.number_input(
        "Amount",
        min_value=0.0,
        step=0.5
    )

    # Category
    category = st.selectbox(
        "Category",
        ["Food", "Transport", "Other"]
    )

    # Add expense button
    if st.button("Add Expense"):
        if expense_name.strip() and amount > 0:

            expense = {
                "Name": expense_name,
                "Amount": amount,
                "Category": category
            }

            st.session_state.expenses.append(expense)

            st.success("Expense added successfully!")

        else:
            st.warning("Please enter an expense name and amount.")

# ---------------- Main area ----------------

st.subheader("Expense List")

filter_category = st.selectbox(
    "Filter by Category",
    ["All", "Food", "Transport", "Other"]
)

if filter_category == "All":
    filtered_expenses = st.session_state.expenses
else:
    filtered_expenses = [
        expense
        for expense in st.session_state.expenses
        if expense["Category"] == filter_category
    ]

if filtered_expenses:
    st.table(filtered_expenses)
else:
    st.info("No expenses added yet.")

total = sum(
    expense["Amount"]
    for expense in filtered_expenses
)

st.metric("Total Expenses", f"{total:.2f}")

# ---------------- Clear expenses ----------------

st.divider()

if st.button("Clear All Expenses"):
    st.session_state.expenses = []
    st.rerun()
