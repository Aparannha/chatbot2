import streamlit as st
from groq import Groq
import os
from dotenv import load_dotenv

# 1. Load the environment variables
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key or not api_key.startswith("gsk_"):
    st.error("Invalid Groq API Key! Please check your .env file.")
    st.stop()

# 2. Initialize the Groq client
client = Groq(api_key=api_key)

st.set_page_config(page_title="Groq AI Chatbot", page_icon="⚡")
st.title("⚡ Groq Fast AI Chatbot")

# Helper function to extract text chunks cleanly for Streamlit
def generate_response(stream_response):
    for chunk in stream_response:
        content = chunk.choices[0].delta.content
        if content is not None:
            yield content

# 3. Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Accept user input
if prompt := st.chat_input("Ask me anything..."):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 6. Generate assistant response
    with st.chat_message("assistant"):
        try:
            stream = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                stream=True,
            )
            
            # Pass our custom generator to Streamlit to display text cleanly
            response = st.write_stream(generate_response(stream))
            
            # Save response to history
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            st.error(f"Groq API Error: {e}")