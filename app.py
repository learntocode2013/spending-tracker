# This file is the page you see in the browser.
from pathlib import Path

import pandas as pd
import streamlit as st

# The fake sample file, found next to this file in the data folder.
SAMPLE_FILE = Path(__file__).parent / "data" / "sample_statement.csv"


def show_payments(payments):
    """Show the total and a list of all payments."""
    st.metric("Total spent", f"${payments['amount'].sum():,.2f}")

    st.subheader(f"All payments ({len(payments)})")
    st.dataframe(
        payments,
        hide_index=True,
        # Show amounts in dollars with two decimals, like $650.00.
        column_config={"amount": st.column_config.NumberColumn(format="$%.2f")},
    )


st.title("Spending Tracker")

if st.button("Try the sample data"):
    show_payments(pd.read_csv(SAMPLE_FILE))
