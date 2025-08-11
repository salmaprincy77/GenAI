import streamlit as st
import requests

st.title("AI-Powered Log Search")

query = st.text_input("Enter log message or error context:")

if st.button("Search Logs"):
    response = requests.post("http://localhost:8000/search", json={"query": query})
    results = response.json()
    for res in results:
        st.json(res)