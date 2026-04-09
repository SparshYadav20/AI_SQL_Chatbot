import streamlit as st
import sqlite3
import pandas as pd

st.title("AI Text to SQL Chatbot")

conn = sqlite3.connect("database.db")

question = st.text_input("Ask your question")

if question:

    if "all students" in question.lower():
        sql = "SELECT * FROM students"

    elif "cse students" in question.lower():
        sql = "SELECT * FROM students WHERE department='CSE'"

    elif "marks above 80" in question.lower():
        sql = "SELECT * FROM students WHERE marks > 80"

    else:
        sql = "SELECT * FROM students"

    df = pd.read_sql_query(sql, conn)

    st.write("### Result")
    st.write(df)