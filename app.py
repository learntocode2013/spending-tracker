# This file is the page you see in the browser.
import csv
import io
import math
import re
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from statistics import median

import altair as alt
import pandas as pd
import streamlit as st

# The fake sample file, found next to this file in the data folder.
SAMPLE_FILE = Path(__file__).parent / "data" / "sample_statement.csv"

# The columns every file must have.
COLUMNS = ["date", "description", "amount"]

# The shops in each category, from SPEC.md. Everything else goes in "Other".
CATEGORIES = {
    "Food": ["Maxi Market", "Lidl", "Wolt", "Glovo", "Coffee Corner", "Bean & Leaf Cafe"],
    "Transport": ["Bolt", "bus pass"],
    "Rent": ["Rent"],
    "Shopping": ["Zara", "H&M", "Bookstore", "TechWorld Electronics"],
    "Subscriptions": ["Netflix", "Spotify", "Cloud Storage Plus", "StreamMax"],
}

# Rules for unusual charges, from SPEC.md.
LARGE_PURCHASE = 200  # dollars; only payments over this are flagged
KNOWN_SUBSCRIPTIONS = ["Netflix", "Spotify", "Cloud Storage Plus"]
MUCH_HIGHER = 3  # times the typical amount; only payments over this are flagged
ENOUGH_PAYMENTS = 3  # a shop needs this many payments before we know what is typical


class WrongFile(Exception):
    """The file cannot be used. The text inside says why, in simple words."""


def read_date(text, line):
    """Check that the text is a real date, and return it like 2026-11-30."""
    if not text.strip():
        raise WrongFile(f"The date is missing on line {line}.")
    try:
        return datetime.strptime(text.strip(), "%Y-%m-%d").date().isoformat()
    except ValueError:
        raise WrongFile(
            f"The date on line {line} is not a real date in the form "
            "year-month-day, like 2026-11-30."
        )


def read_amount(text, line):
    """Turn the text into a number. It must not be below zero."""
    if not text.strip():
        raise WrongFile(f"The amount is missing on line {line}.")
    try:
        amount = float(text)
    except ValueError:
        amount = math.nan
    # Python also accepts the words "nan" and "inf" as numbers. We do not.
    if not math.isfinite(amount):
        raise WrongFile(
            f"The amount on line {line} is not a number. "
            "Use only digits and a dot, like 12.50."
        )
    if amount < 0:
        raise WrongFile(
            f"The amount on line {line} is negative. "
            "This app only works with payments, not refunds or money coming in."
        )
    return amount


def read_statement(content):
    """Turn an uploaded file into a table of payments, or raise WrongFile."""
    try:
        text = content.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = "\0"
    # Text files never contain this character, but pictures and other files do.
    if "\0" in text:
        raise WrongFile(
            "This file is not a CSV text file. It may be a picture or another kind of "
            "file. If it comes from a spreadsheet, save it again as \"CSV UTF-8\"."
        )
    if not text.strip():
        raise WrongFile("This file is empty.")

    reader = csv.reader(io.StringIO(text, newline=""), strict=True)
    header = None
    payments = []
    try:
        for row in reader:
            line = reader.line_num
            # Skip blank lines.
            if not row or (len(row) == 1 and not row[0].strip()):
                continue

            # The first line with text must hold the column names.
            if header is None:
                header = row
                missing = [name for name in COLUMNS if name not in header]
                if missing:
                    raise WrongFile(
                        f"Missing column: {', '.join(missing)}. The first line of the file "
                        "must be: date,description,amount (small letters, no spaces)."
                    )
                for name in COLUMNS:
                    if header.count(name) > 1:
                        raise WrongFile(f"The column {name} is in the file more than once.")
                continue

            if len(row) != len(header):
                raise WrongFile(
                    f"Line {line} does not match the column names. It has {len(row)} "
                    f"value(s), but there should be {len(header)}. "
                    "Check for a missing or extra comma."
                )
            values = dict(zip(header, row))
            payments.append(
                {
                    "date": read_date(values["date"], line),
                    "description": values["description"],
                    "amount": read_amount(values["amount"], line),
                }
            )
    except csv.Error:
        raise WrongFile(
            f"Line {reader.line_num} could not be read. "
            "Check for a quote mark (\") that is missing or in the wrong place."
        )

    if not payments:
        raise WrongFile("This file has column names, but no payments.")
    return pd.DataFrame(payments, columns=COLUMNS)


def has_shop_name(description, shop):
    """Check if the shop's name is in the description, as whole words."""
    # No letter or digit may touch the name, so "Rent" is not found in "Parents".
    # re.escape makes special characters in a name count as normal text.
    pattern = r"(?<!\w)" + re.escape(shop) + r"(?!\w)"
    return re.search(pattern, description, re.IGNORECASE) is not None


def find_category(description):
    """Return the first category with a shop named in the description."""
    for category, shops in CATEGORIES.items():
        for shop in shops:
            if has_shop_name(description, shop):
                return category
    return "Other"


def find_shop(description):
    """Return the shop's name from CATEGORIES, or the full description for other shops."""
    for shops in CATEGORIES.values():
        for shop in shops:
            if has_shop_name(description, shop):
                return shop
    return description


def exact(amount):
    """Turn an amount into an exact decimal number, so 3 x $5.10 is $15.30 and not a bit more."""
    return Decimal(str(amount))


def find_reasons(payment, shop_amounts, times):
    """Return a list of reasons why this payment is unusual. Empty means it is normal.

    shop_amounts: the amounts of all payments at the same shop.
    times: how often this shop charged this amount on this day.
    """
    reasons = []

    if payment["amount"] > LARGE_PURCHASE and payment["category"] != "Rent":
        reasons.append(f"Large purchase: this is over ${LARGE_PURCHASE}.")

    # The median is the middle amount when all amounts are sorted.
    typical = median(shop_amounts)
    if len(shop_amounts) >= ENOUGH_PAYMENTS and exact(payment["amount"]) > MUCH_HIGHER * typical:
        reasons.append(
            f"Much higher than usual: this is more than {MUCH_HIGHER} times "
            f"the typical ${typical:,.2f} at this shop."
        )

    if times > 1:
        how_often = "twice" if times == 2 else f"{times} times"
        reasons.append(
            f"Possible double charge: this shop charged ${payment['amount']:,.2f} "
            f"{how_often} on this day."
        )

    is_known = any(has_shop_name(payment["description"], shop) for shop in KNOWN_SUBSCRIPTIONS)
    if payment["category"] == "Subscriptions" and not is_known:
        known = ", ".join(KNOWN_SUBSCRIPTIONS)
        reasons.append(f"New subscription: not one of the usual ones ({known}).")

    return reasons


def show_unusual_charges(payments):
    """Show each unusual charge once, with every reason it was flagged."""
    payments = payments.assign(shop=payments["description"].map(find_shop))

    # Collect the amounts of each shop, to find out what is typical there.
    amounts = {}
    for shop, amount in zip(payments["shop"], payments["amount"]):
        amounts.setdefault(shop, []).append(exact(amount))

    unusual = []
    # Payments with the same day, shop and amount form one group, so a double charge
    # is shown once. Most groups have only one payment.
    for (_, shop, _), group in payments.groupby(["date", "shop", "amount"], sort=False):
        payment = group.iloc[0].to_dict()
        reasons = find_reasons(payment, amounts[shop], times=len(group))
        if reasons:
            # The same shop can be written in different ways. Show each way once.
            name = " / ".join(group["description"].unique())
            unusual.append((payment, name, reasons))

    st.subheader(f"Unusual charges ({len(unusual)})")
    if not unusual:
        st.write("Nothing unusual was found in this file.")

    for payment, name, reasons in unusual:
        with st.container(border=True):
            # st.text shows the text exactly as it is in the file, even symbols like * or $.
            st.text(f"{payment['date']}   {name}   ${payment['amount']:,.2f}")
            for reason in reasons:
                st.text(reason)


def show_category_chart(payments):
    """Show a bar for each category with its total, the biggest first."""
    totals = payments.groupby("category", as_index=False)["amount"].sum()
    totals = totals.sort_values("amount", ascending=False)

    # Charts sort names by the alphabet unless we give the order ourselves.
    biggest_first = totals["category"].tolist()
    bars = alt.Chart(totals).encode(
        x=alt.X("amount:Q", title="Amount spent", axis=alt.Axis(format="$,.2f")),
        y=alt.Y("category:N", title=None, sort=biggest_first),
        # The exact amount in dollars, like $650.00.
        text=alt.Text("amount:Q", format="$,.2f"),
        tooltip=[
            alt.Tooltip("category:N", title="Category"),
            alt.Tooltip("amount:Q", title="Amount spent", format="$,.2f"),
        ],
    )
    # Draw the bars, then write each amount next to its bar.
    amounts = bars.mark_text(align="left", dx=5, color="gray")

    st.subheader("Spending by category")
    st.altair_chart(bars.mark_bar() + amounts)


def show_payments(payments):
    """Show the total, the chart, the unusual charges, and a list of all payments."""
    payments = payments.assign(category=payments["description"].map(find_category))

    st.metric("Total spent", f"${payments['amount'].sum():,.2f}")

    show_category_chart(payments)

    show_unusual_charges(payments)

    # By default, Streamlit sets the column widths from the first payments only, and cuts
    # longer text. So we work out the widths (in pixels) from all payments.
    # A row has room for 3 lines. One line fits half of the longest description, because
    # text wraps between words and can leave some space empty. A letter is about 9 wide.
    # encode() counts wide characters, such as emojis, as more than one letter.
    longest = max(len(text.encode()) for text in payments["description"])
    # The 12 is for the empty space at the sides. With 16, the sample would not fit on a phone.
    description_width = max(100, 12 + math.ceil(longest * 9 / 2))
    # A digit is 7 wide. The 16 is the empty space at the sides.
    longest_amount = max(len(f"${amount:,.2f}") for amount in payments["amount"])
    # The heading "Amount" needs 66 when it is sorted, because it then also has an arrow.
    amount_width = max(69, 16 + longest_amount * 7)

    st.subheader(f"All payments ({len(payments)})")
    st.dataframe(
        payments,
        hide_index=True,
        row_height=65,  # Streamlit only wraps text in rows taller than 64
        # The heading people see above each column.
        column_config={
            "date": "Date",
            "description": st.column_config.TextColumn("Description", width=description_width),
            # Show amounts in dollars with a comma for thousands, like $1,250.00.
            "amount": st.column_config.NumberColumn(
                "Amount", format="$%,.2f", width=amount_width
            ),
            # Wide enough for the longest category, "Subscriptions".
            "category": st.column_config.TextColumn("Category", width=97),
        },
    )


st.title("Spending Tracker")

st.warning("Demo only. Do not upload a real bank statement.")

# The uploaded file is only kept in memory. We never save it.
uploaded_file = st.file_uploader("Upload a CSV file (date,description,amount)", type="csv")

if st.button("Try the sample data"):
    show_payments(pd.read_csv(SAMPLE_FILE))
elif uploaded_file is not None:
    try:
        payments = read_statement(uploaded_file.getvalue())
    except WrongFile as problem:
        st.error(f"This file cannot be used. {problem}")
    else:
        show_payments(payments)
