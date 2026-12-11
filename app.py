import json
import requests
import streamlit as st

# Configure Streamlit page
st.set_page_config(page_title="My AI Chatbot",page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded")

# Custom CSS for chatbot interface
st.markdown("""
<style>
    .stApp {
        background-color: #0E1117;
    }
    .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    [data-testid="stSidebar"] {
        background-color: #161B22;
        border-right: 1px solid #30363D;
    }
    .main-title {
        font-size: 38px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
        color: #FFFFFF;
    }
    .subtitle {
        text-align: center;
        color: #9CA3AF;
        font-size: 16px;
        margin-bottom: 35px;
    }
    .welcome-box {
        background: linear-gradient(135deg, #1E293B, #312E81);
        padding: 30px;
        border-radius: 16px;
        text-align: center;
        margin-top: 40px;
        margin-bottom: 25px;
        border: 1px solid #3730A3;
    }
    .welcome-box h2 {
        color: white;
        font-size: 27px;
    }
    .welcome-box p {
        color: #D1D5DB;
        font-size: 15px;
    }
    .stButton button {
        border-radius: 10px;
        border: 1px solid #374151;
        min-height: 48px;
        transition: 0.2s;
    }
    .stButton button:hover {
        border-color: #818CF8;
        color: #A5B4FC;
    }
    [data-testid="stChatMessage"] {
        border-radius: 14px;
        padding: 12px;
        margin-bottom: 12px;
    }
</style>
""", unsafe_allow_html=True)

# FastAPI backend URL
API_URL = "https://llm-powered-chatbot.onrender.com/chat"

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# Sidebar
with st.sidebar:
    st.title("🤖 My AI Chatbot")
    st.caption("Your personal AI assistant")
    st.divider()
    st.subheader("⚙️ Chat Settings")

    # Select chatbot role
    role = st.selectbox(
        "Choose chatbot role",
        ["Python Tutor",
         "AI/ML Tutor",
         "General Assistant"]
    )
    st.divider()
    st.subheader("💬 Conversation")

    # Clear chat
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    # Download chat history
    if st.session_state.messages:
        chat_history = json.dumps(
            st.session_state.messages,
            indent=4)

        st.download_button(
            "📥 Download Chat History",
            data=chat_history,
            file_name="chat_history.json",
            mime="application/json",
            use_container_width=True)

    st.divider()
    st.caption("Powered by Gemini + LangChain")
    st.caption("Built with Python and FastAPI")

# Main chatbot heading
st.markdown(
    '<div class="main-title">🤖 My AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask questions, learn concepts and explore AI.'
    '</div>',
    unsafe_allow_html=True
)

# Welcome screen
if not st.session_state.messages:
    st.html("""
        <div style="
            background: linear-gradient(135deg, #1E293B, #312E81);
            padding: 35px;
            border-radius: 18px;
            text-align: center;
            margin-top: 35px;
            margin-bottom: 30px;
            border: 1px solid #3730A3;
        ">
            <h2 style="color: white; margin-bottom: 15px;">
                👋 Welcome! How can I help you?
            </h2>

            <p style="color: #D1D5DB; font-size: 16px;">
                I am your AI assistant.
                Choose a chatbot role and start a conversation.
            </p>
        </div>
    """)

    st.markdown("### ✨ Try asking something")
    col1, col2 = st.columns(2)
    with col1:
        if st.button(
            "🐍 Teach me Python basics",
            use_container_width=True
        ):
            st.session_state.pending_prompt = (
                "Teach me Python basics with simple examples."
            )
            st.rerun()

        if st.button(
            "🧠 Explain machine learning",
            use_container_width=True
        ):
            st.session_state.pending_prompt = (
                "Explain machine learning with a practical example."
            )
            st.rerun()

    with col2:
        if st.button(
            "🤖 What are LLMs?",
            use_container_width=True
        ):
            
            st.session_state.pending_prompt = (
                "Explain Large Language Models in simple language."
            )
            st.rerun()

        if st.button(
            "💻 Help me debug Python code",
            use_container_width=True
        ):
            st.session_state.pending_prompt = (
                "Help me understand how to debug Python code."
            )
            st.rerun()

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
user_input = st.chat_input(
    "Ask me anything...")


# Check suggested prompt
if st.session_state.pending_prompt:
    user_input = st.session_state.pending_prompt
    st.session_state.pending_prompt = None

# Process user message
if user_input:
    if len(user_input) > 5000:
        st.warning(
            "Message is too long. Maximum 5000 characters.")

    elif not user_input.strip():
        st.warning("Please enter a message.")
    else:
        # Add user message to chat history
        st.session_state.messages.append({
            "role": "user",
            "content": user_input})

        with st.chat_message("user"):
            st.markdown(user_input)

        try:
            with st.chat_message("assistant"):
                with st.spinner("Gemini is thinking..."):

                    # Send conversation to FastAPI
                    response = requests.post(
                        API_URL,
                        json={
                            "messages": st.session_state.messages,
                            "role": role
                        },
                        timeout=120)

                    # Check HTTP errors
                    response.raise_for_status()

                    # Convert JSON response
                    data = response.json()

                    # Extract chatbot response
                    answer = (
                        data.get("reply")
                        if isinstance(data, dict)
                        else None)

                    if not answer:
                        st.error(
                            "The backend returned an invalid response.")

                    else:
                        # Display assistant response
                        st.markdown(answer)

                        # Save assistant response
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": answer})

        except requests.exceptions.Timeout:
            st.error(
                "The request timed out. Please try again.")

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to FastAPI. "
                "Please check your backend.")

        except requests.exceptions.HTTPError:
            try:
                error = response.json().get(
                    "detail",
                    "Unknown backend error."
                )
            except (ValueError, AttributeError):
                error = (
                    f"Backend returned HTTP {response.status_code}: "
                    f"{response.text[:300]}"
                )

            st.error(error)

        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")

        except ValueError:
            st.error(
                "The backend returned invalid JSON.")

        except Exception as e:
            st.error(f"Unexpected error: {e}")

        # Refresh conversation
        st.rerun()

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:#6B7280; "
    "font-size:12px;'>"
    "Built with Streamlit, FastAPI, LangChain and Google Gemini"
    "</p>",
    unsafe_allow_html=True)
