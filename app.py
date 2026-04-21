import streamlit as st
import pandas as pd
import urllib.parse

st.title("📅 Rota Shift Email Generator")

# ---- SAMPLE DATA (replace with your real data later) ----
data = {
    "Name": ["swarup.kumar.macha", "tanmay.e.gupta", "vaibhavi.thrikovela"],
    "13": ["N", "1", "2"],
    "14": ["", "1", "2"],
    "15": ["", "", ""],
    "16": ["", "", ""],
    "17": ["", "", ""],
    "18": ["", "", ""],
    "19": ["", "", ""],
}

df = pd.DataFrame(data)

st.subheader("Preview Table")
st.dataframe(df)

# ---- FUNCTION TO CREATE HTML TABLE ----
def create_html_table(df):
    html = "<table border='1' cellpadding='5' cellspacing='0' style='border-collapse:collapse;font-family:Calibri;'>"

    # Header
    html += "<tr>"
    for col in df.columns:
        html += f"<th style='background-color:#4CAF50;color:white;text-align:center'>{col}</th>"
    html += "</tr>"

    # Rows
    for _, row in df.iterrows():
        html += "<tr>"
        for val in row:
            val = str(val).strip()

            if val == "1":
                color = "#d97a2b"   # orange
            elif val == "2":
                color = "#8c4b1f"   # dark orange
            elif val.upper() == "N":
                color = "#00bcd4"   # blue
            else:
                color = "#ffffff"   # white

            html += f"<td style='background-color:{color};text-align:center'>{val}</td>"

        html += "</tr>"

    html += "</table>"
    return html


# ---- BUTTON TO OPEN OUTLOOK ----
if st.button("📧 Send Email via Outlook"):
    html_table = create_html_table(df)

    subject = "Rota Shift Schedule"
    body = f"""
    <html>
    <body>
    <p>Hi Team,</p>
    <p>Please find the rota schedule below:</p>
    {html_table}
    <br>
    <p>Regards,<br>Swarup</p>
    </body>
    </html>
    """

    # Encode for mailto
    mailto_link = f"mailto:?subject={urllib.parse.quote(subject)}&body={urllib.parse.quote(body)}"

    st.markdown(f"[👉 Click here to open Outlook]( {mailto_link} )")
