import streamlit as st
from google import genai

# 1. Page Configuration & Custom styling
st.set_page_config(page_title="Super AI Bot", page_icon="⚡", layout="centered")

# Custom CSS for better UI styling
st.markdown("""
    <style>
    .main-title { font-size: 40px; font-weight: bold; color: #4A90E2; text-align: center; margin-bottom: 5px; }
    .subtitle { text-align: center; color: #777777; font-size: 16px; margin-bottom: 25px; }
    </style>
""", unsafe_allow_html=True)

# 2. Left Sidebar
with st.sidebar:
    st.title("Settings")
    st.write("Yahan se aap bot ko control kar sakte hain.")
    
    # Language/Personality options in Sidebar
    bot_mood = st.selectbox(
        "Bot ka behavior select karein:",
        ["Friendly Assistant", "Professional Coder", "Meiteilon Teacher"]
    )
    
    st.divider()
    if st.button("Clear Chat History 🧹", use_container_width=True):
        st.session_state.messages = []
        if "chat" in st.session_state:
            del st.session_state["chat"]
        st.rerun()

# 3. Main Screen Text Layout
st.markdown('<div class="main-title">AMINUL islam AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">An intelligent multilingual assistant</div>', unsafe_allow_html=True)

# --- SECURE API KEY MANAGEMENT FOR GITHUB ---
# GitHub par code push karne ke liye ye ekdum safe format hai
if "GEMINI_API_KEY" in st.secrets:
    API_KEY = st.secrets["GEMINI_API_KEY"]
else:
    # Local laptop par testing ke liye backup key
    API_KEY = "AQ.Ab8RN6JUMTe33HDWXNc8EPSN1yns8CZ-h961Ux31FyXcxlh1Xw"

# --- SYSTEM INSTRUCTION FOR SAME LANGUAGE REPLY ---
instruction = (
    "You are an intelligent AI assistant. CRITICAL RULE: Always detect the language of the user's input "
    "and reply strictly in that SAME language. If user asks in Meiteilon, reply in Meiteilon. "
    "If in Hinglish, reply in Hinglish. If in Hindi, reply in Hindi. If in English, reply in English."
)

if bot_mood == "Professional Coder":
    instruction += " You are also an expert software engineer. Provide precise code answers with explanations."
elif bot_mood == "Meiteilon Teacher":
    instruction += " You are also a Meiteilon expert, explain concepts clearly in Manipuri."

# Initialize GenAI Client safely
if "client" not in st.session_state:
    st.session_state.client = genai.Client(api_key=API_KEY)

# Track if mood has changed to recreate the chat session correctly
if "current_mood" not in st.session_state:
    st.session_state.current_mood = bot_mood

# Create or Update Chat Session safely
if "chat" not in st.session_state or st.session_state.current_mood != bot_mood:
    st.session_state.current_mood = bot_mood
    st.session_state.chat = st.session_state.client.chats.create(
        model="gemini-2.5-flash",
        config={"system_instruction": instruction}
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. Stable Chat Input box at the bottom (Pure Standard Text Base)
if user_input := st.chat_input("Ask me anything..."):
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("Analyzing..."):
            try:
                response = st.session_state.chat.send_message(user_input)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"Error: {e}")