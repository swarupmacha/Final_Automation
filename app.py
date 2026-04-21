import streamlit as st
import pandas as pd
import urllib.parse

st.set_page_config(page_title="ROTA Generator", layout="wide")
st.title("📊 ROTA Email Generator")

# Upload file
uploaded_file = st.file_uploader("Upload Excel File", type=["xlsx"])

if uploaded_file:

    xls = pd.ExcelFile(uploaded_file)
    sheet_name = st.selectbox("Select Sheet", xls.sheet_names)

    col1, col2 = st.columns(2)

    with col1:
        start_day = st.number_input("Start Day", 1, 31, 19)
    with col2:
        end_day = st.number_input("End Day", 1, 31, 23)

    if st.button("Generate Email"):

        # ==============================
        # READ + CLEAN DATA
        # ==============================
        df = pd.read_excel(uploaded_file, sheet_name=sheet_name, header=1)

        df = df[df["Name"].notna()]
        df = df[df["Name"] != "D&T"]

        valid_cols = [col for col in df.columns if col == "Name" or str(col).isdigit()]
        df = df[valid_cols]

        week_dates = list(range(start_day, end_day + 1))
        cols = ["Name"] + [col for col in df.columns if str(col) in map(str, week_dates)]

        week_df = df[cols]
        week_df = week_df.dropna(how='all', subset=cols[1:])
        week_df = week_df.fillna("")
        week_df.columns = ["Name"] + [str(d) for d in week_dates]
        week_df = week_df.astype(str).reset_index(drop=True)

        # ==============================
        # PREVIEW
        # ==============================
        st.subheader("Preview")
        st.dataframe(week_df)

        # ==============================
        # CREATE CLEAN HTML TABLE (WORKS IN OUTLOOK)
        # ==============================
        table_html = "<table border='1' cellspacing='0' cellpadding='6'>"

        # Header
        table_html += "<tr>"
        for col in week_df.columns:
            table_html += f"<th>{col}</th>"
        table_html += "</tr>"

        # Rows
        for _, row in week_df.iterrows():
            table_html += "<tr>"
            for val in row:
                table_html += f"<td>{val}</td>"
            table_html += "</tr>"

        table_html += "</table>"

        # ==============================
        # EMAIL BODY
        # ==============================
        email_body = f"""
Hi All,<br><br>

Please find below your shifts for upcoming week.<br><br>

Note: You all will be doing complete 9 hours shifts.<br><br>

Please ensure to come in shifts on time and follow escalation matrix.<br><br>

The shift timings are as follows:<br><br>

1st Shift: 5:30 am to 2:30 pm (IST)<br>
2nd Shift: 1:30 pm to 10:30 pm (IST)<br>
Night Shift: 9:30 pm to 6:30 am (IST)<br><br>

{table_html}

<br><br>
Thanks & Regards,<br>
Your Name
"""

        # ==============================
        # EXTRACT EMAIL IDS
        # ==============================
        names = week_df["Name"].dropna().unique()
        email_list = [name.strip() + "@gmail.com" for name in names]

        # Outlook uses ; separator
        to_emails = ";".join(email_list)

        # ==============================
        # SUBJECT
        # ==============================
        subject = f"24x7 Monitoring Shifts - {start_day} to {end_day} {sheet_name} 2026"

        # ==============================
        # ENCODE FOR MAILTO
        # ==============================
        encoded_subject = urllib.parse.quote(subject)
        encoded_body = urllib.parse.quote(email_body)
        encoded_to = urllib.parse.quote(to_emails)

        mailto_link = (
            f"mailto:{encoded_to}"
            f"?subject={encoded_subject}"
            f"&body={encoded_body}"
        )

        # ==============================
        # OPEN OUTLOOK BUTTON
        # ==============================
        st.markdown(
            f'<a href="{mailto_link}">'
            f'<button style="padding:10px 20px;font-size:16px;">📧 Open Outlook</button>'
            f'</a>',
            unsafe_allow_html=True
        )

        # ==============================
        # OPTIONAL VIEW
        # ==============================
        if st.checkbox("Show Email Body"):
            st.text_area("Email Content", email_body, height=300)

        st.success("✅ Email Draft Ready! Click button to open Outlook.")
