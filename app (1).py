import streamlit as st
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="My Website Assistant",
    page_icon="🤖",
    layout="centered"
)

# --- API SETUP ---
# Tries to get the key from Streamlit secrets first (secure for GitHub), 
# otherwise falls back to the hardcoded key.
try:
    API_KEY = st.secrets["OPENAI_API_KEY"]
except:
    # REPLACE WITH YOUR ACTUAL KEY IF RUNNING LOCALLY WITHOUT SECRETS
    API_KEY = "[PASTE_YOUR_KEY_HERE]"

if not API_KEY or API_KEY == "[PASTE_YOUR_KEY_HERE]":
    st.error("⚠️ API Key missing. Please set it in .streamlit/secrets.toml or code.")
    st.stop()

# Initialize OpenAI client
client = OpenAI(api_key=API_KEY)

# --- CHAT ENGINE ---
# Set default model
if "openai_model" not in st.session_state:
    st.session_state["openai_model"] = "gpt-3.5-turbo"

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- UI LAYOUT ---
st.title("🤖 Helpful Assistant")
st.caption("Powered by OpenAI ChatGPT")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("How can I help you today?"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate assistant response
    with st.chat_message("assistant"):
        try:
            stream = client.chat.completions.create(
                model=st.session_state["openai_model"],
                messages=[
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ],
                stream=True,
            )
            response = st.write_stream(stream)

        except Exception as e:
            response = f"An error occurred: {e}"
            st.error(response)

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
