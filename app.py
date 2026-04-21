import streamlit as st
import pandas as pd

st.title("📅 Rota Shift Email Generator")

# Sample data
data = {
    "Name": ["swarup.kumar.macha", "tanmay.e.gupta", "vaibhavi.thrikovela"],
    "13": ["N", "1", "2"],
    "14": ["", "1", "2"],
    "15": ["", "", ""],
}
df = pd.DataFrame(data)

# Create HTML table
def create_html(df):
    html = "<table border='1' cellpadding='5' cellspacing='0' style='border-collapse:collapse;font-family:Calibri;'>"

    html += "<tr>"
    for col in df.columns:
        html += f"<th style='background-color:#4CAF50;color:white'>{col}</th>"
    html += "</tr>"

    for _, row in df.iterrows():
        html += "<tr>"
        for val in row:
            val = str(val)

            if val == "1":
                color = "#d97a2b"
            elif val == "2":
                color = "#8c4b1f"
            elif val.upper() == "N":
                color = "#00bcd4"
            else:
                color = "#ffffff"

            html += f"<td style='background-color:{color};text-align:center'>{val}</td>"

        html += "</tr>"

    html += "</table>"
    return html

html_table = create_html(df)

# 👇 THIS IS THE FIX
st.subheader("👉 Copy this (Rendered Table)")
st.markdown(html_table, unsafe_allow_html=True)

st.info("Copy the table above and paste into Outlook mail body")
