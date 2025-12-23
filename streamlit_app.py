import streamlit as st
from google.cloud import dialogflow_v2 as dialogflow
import os
import uuid
import time

# ---------- CONFIG ----------
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "dialogflow_key.json"
PROJECT_ID = "customersupportbot-spbf"   # your Dialogflow project ID
LANGUAGE_CODE = "en"

# ---------- PAGE SETUP ----------
st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Customer Support Chatbot")
st.caption("24/7 AI-powered customer support assistant")

# ---------- SESSION STATE ----------
if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------- DIALOGFLOW FUNCTION ----------
def detect_intent(text):
    session_client = dialogflow.SessionsClient()
    session = session_client.session_path(PROJECT_ID, st.session_state.session_id)

    text_input = dialogflow.TextInput(
        text=text,
        language_code=LANGUAGE_CODE
    )

    query_input = dialogflow.QueryInput(text=text_input)

    response = session_client.detect_intent(
        request={"session": session, "query_input": query_input}
    )

    #1. Try fulfillment_text first
    reply = response.query_result.fulfillment_text

    #2. If empty, extract from fulfillment_messages
    if not reply and response.query_result.fulfillment_messages:
        for msg in response.query_result.fulfillment_messages:
            if msg.text and msg.text.text:
                reply = msg.text.text[0]
                break

    #3. Absolute fallback (should not happen)
    if not reply:
        reply = "Sorry, I couldn’t generate a response at the moment."

    return reply


# ---------- DISPLAY CHAT HISTORY ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------- USER INPUT ----------
user_input = st.chat_input("Type your message here...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Bot thinking...
    with st.chat_message("assistant"):
        with st.spinner("Typing..."):
            time.sleep(0.8)  # typing effect
            try:
                bot_reply = detect_intent(user_input)
            except Exception:
                bot_reply = "Sorry, something went wrong. Please try again."

        st.markdown(bot_reply)

    # Save bot reply
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

# ---------- FOOTER ----------
st.divider()
st.caption(
    "Built using Dialogflow, OpenAI GPT (fallback), Flask, ngrok, and Streamlit"
)
