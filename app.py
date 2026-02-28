from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import sqlite3
import google.generativeai as genai


# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="IntelliSQL",
    page_icon="🤖",
    layout="centered"
)


# ---------------------------
# Sidebar
# ---------------------------
with st.sidebar:
    st.title("🤖 IntelliSQL")
    st.info(
        """
        Convert English to SQL using Gemini AI
        and retrieve data from SQLite database.
        """
    )
    st.write("Project Demo")


# ---------------------------
# Load API Key
# ---------------------------
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


# ---------------------------
# Gemini Function
# ---------------------------
def get_gemini_response(question, prompt):

    model = genai.GenerativeModel("gemini-2.5-flash")

    response = model.generate_content(
        [prompt[0], question]
    )

    return response.text


# ---------------------------
# SQL Function
# ---------------------------
def read_sql_query(sql, db):

    conn = sqlite3.connect(db)

    cur = conn.cursor()

    cur.execute(sql)

    rows = cur.fetchall()

    conn.commit()

    conn.close()

    return rows


# ---------------------------
# Prompt
# ---------------------------
prompt = [
    """
You are an expert in converting English questions to SQL query.

The SQL database has the name STUDENT and has the following columns
NAME, CLASS, SECTION

Example 1:
How many records are present?
SELECT COUNT(*) FROM STUDENT;

Example 2:
Show students in Data Science class
SELECT * FROM STUDENT WHERE CLASS="Data Science";

Do not add ``` or SQL word in output.
"""
]


# ---------------------------
# UI
# ---------------------------
st.title("🤖 IntelliSQL AI Assistant")

st.markdown(
    """
Ask questions in English and get data from the database.
"""
)


question = st.text_input(
    "Enter your question",
    placeholder="Example: Show all students"
)

submit = st.button("Run Query 🚀")


# ---------------------------
# Run
# ---------------------------
if submit:

    if question:

        try:

            # Gemini response
            response = get_gemini_response(
                question,
                prompt
            )

            st.subheader("Generated SQL")
            st.code(response, language="sql")

            # Run SQL
            data = read_sql_query(
                response,
                "student.db"
            )

            st.subheader("Result")

            if data:
                st.table(data)
                st.success("Query executed")
            else:
                st.warning("No data found")

        except Exception as e:

            st.error(e)

    else:

        st.warning("Please enter a question")