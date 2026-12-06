
import json

import requests
import streamlit as st


st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

st.title("My AI Chatbot")

API_URL = "http://127.0.0.1:8000/chat"

if "messages" not in st.session_state:
    st.session_state.messages = []


role = st.selectbox(
    "Choose chatbot role",
    ["Python Tutor", "AI/ML Tutor", "General Assistant"]
)


col1, col2 = st.columns([1, 2])

with col1:
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

with col2:
    if st.session_state.messages:
        chat_history = json.dumps(
            st.session_state.messages,
            indent=4
        )

        st.download_button(
            "Download Chat History",
            data=chat_history,
            file_name="chat_history.json",
            mime="application/json"
        )


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


user_input = st.chat_input("Ask me anything...")


if user_input:
    if len(user_input) > 5000:
        st.warning("Message is too long. Maximum 5000 characters.")

    elif not user_input.strip():
        st.warning("Please enter a message.")

    else:
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        try:
            with st.spinner("Gemini is thinking..."):
                response = requests.post(
                    API_URL,
                    json={
                        "messages": st.session_state.messages,
                        "role": role
                    },
                    timeout=120
                )

                response.raise_for_status()
                data = response.json()

            answer = data.get("reply") if isinstance(data, dict) else None

            if not answer:
                st.error("The backend returned an invalid response.")
            else:
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                st.rerun()

        except requests.exceptions.Timeout:
            st.error("The request timed out. Please try again.")

        except requests.exceptions.ConnectionError:
            st.error("Cannot connect to FastAPI. Make sure the backend is running.")

        except requests.exceptions.HTTPError:
            try:
                error = response.json().get("detail", "Unknown backend error.")
            except ValueError:
                error = "The backend returned an invalid error response."

            st.error(error)

        except requests.exceptions.RequestException as e:
            st.error(f"Request failed: {e}")

        except ValueError:
            st.error("The backend returned invalid JSON.")
