import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="HOP-advance", page_icon="🤖")
st.title("🤖 HOP-advance")
st.caption("Powered by Pollinations.ai")

api_key = os.environ.get("POLLINATIONS_API_KEY")
if not api_key:
    st.error("API Key missing! Set POLLINATIONS_API_KEY first.")
    st.stop()

client = OpenAI(
    base_url="https://gen.pollinations.ai/v1",
    api_key=api_key
)

# Automatically grab the first active text model from Pollinations
if "active_model" not in st.session_state:
    try:
        models = client.models.list()
        st.session_state.active_model = models.data[0].id
    except Exception:
        st.session_state.active_model = "openai"

SYSTEM_PROMPT = (
    "You are HOP-advance, a highly intelligent, sharp, and helpful AI assistant. "
    "Always introduce yourself as HOP-advance when asked."
)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

if prompt := st.chat_input("Ask HOP-advance anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("HOP-advance is thinking..."):
        response = client.chat.completions.create(
            model=st.session_state.active_model,
            messages=st.session_state.messages
        )

    reply = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)
