import streamlit as st
import requests

st.set_page_config(page_title="CogniSync AI", page_icon="🤖")

st.title("🤖 CogniSync AI Assistant")

st.write("Manage your tasks and notes using AI")

query = st.text_input("Enter your request:")

if st.button("Submit"):
    if query:
        try:
            res = requests.get(fetch(`/chat?query=${input}`))
            data = res.json()
            st.success(data["response"])
        except:
            st.error("❌ Backend not running. Start FastAPI server first.")