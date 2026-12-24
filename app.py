import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("🤖 AI Chatbot")
st.caption("A conversational AI demo powered by OpenAI.")

api_key = st.secrets.get("OPENAI_API_KEY", os.getenv("OPENAI_API_KEY", ""))
if not api_key:
    st.info("Add OPENAI_API_KEY in your environment or Streamlit secrets to start chatting.")
    st.stop()

client = OpenAI(api_key=api_key)
model = st.sidebar.selectbox("Model", ["gpt-4o-mini", "gpt-4.1-mini"])
system_prompt = st.sidebar.text_area("System prompt", "You are a helpful, clear, and friendly assistant.")
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask me anything...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages
                )
                answer = response.choices[0].message.content or "I couldn't generate a response."
            except Exception as exc:
                answer = f"Error: {exc}"
            st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})

if st.sidebar.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()
