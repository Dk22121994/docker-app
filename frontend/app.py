import os
import requests
import streamlit as st

BACKEND_URL = os.getenv("BACKEND_URL", "http://backend:8000")

st.set_page_config(page_title="First-Cut AI Assistant", layout="centered")
st.title("AI Chat Assistant")

# Sidebar Settings
with st.sidebar:
    st.header("Settings")
    system_prompt = st.text_area(
        "System Role / Instructions",
        value="You are a helpful, concise AI assistant.",
        height=100,
    )
    temperature = st.slider("Creativity (Temperature)", 0.0, 1.0, 0.7, 0.1)
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat Input
if prompt := st.chat_input("Ask anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            payload = {
                "messages": st.session_state.messages,
                "system_prompt": system_prompt,
                "temperature": temperature,
            }
            res = requests.post(f"{BACKEND_URL}/chat", json=payload)
            if res.status_code == 200:
                reply = res.json()["reply"]
            else:
                reply = f"Error: {res.text}"
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
