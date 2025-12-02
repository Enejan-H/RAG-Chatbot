import streamlit as st
import requests

st.title("RAG Chatbot")

question = st.text_input("Ask a question:")
if st.button("Send"):
    response = requests.post("http://127.0.0.1:8000/query", json={"question": question})
    st.write(response.json()["answer"])
