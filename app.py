import streamlit as st
from src.sql_generator import generate_sql

st.set_page_config(page_title="AI SQL Query Generator")

st.title("🗄️ AI SQL Query Generator")

query = st.text_area(
    "Describe What You Want",
    height=150
)

database = st.selectbox(
    "Database",
    ["MySQL", "PostgreSQL", "SQL Server"]
)

if st.button("Generate SQL"):

    if query:

        sql = generate_sql(
            query,
            database
        )

        st.subheader("Generated SQL Query")

        st.code(sql, language="sql")

    else:
        st.warning("Please enter a query description.")