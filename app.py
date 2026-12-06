
import streamlit as st
import requests
import json

# Page title
st.title("My AI Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Select chatbot role
role = st.selectbox(
    "Choose chatbot role",
    ["Python Tutor", "AI/ML Tutor", "General Assistant"]
)

# Clear chat history
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Download conversation history
if st.session_state.messages:
    chat_data = json.dumps(
        st.session_state.messages,
        indent=4
    )

    st.download_button(
        label="Download Chat History",
        data=chat_data,
        file_name="chat_history.json",
        mime="application/json"
    )

# Get user input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Validate user input
    if not user_input.strip():
        st.warning("Please enter a message.")

    elif len(user_input) > 5000:
        st.warning("Message is too long. Maximum 5000 characters.")

    else:
        # Save user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.write(user_input)

        try:
            # Send request to FastAPI
            with st.spinner("Gemini is thinking..."):

                response = requests.post(
                    "http://127.0.0.1:8000/chat",
                    json={
                        "messages": st.session_state.messages,
                        "role": role
                    },
                    timeout=120
                )

                response.raise_for_status()

                # Convert API response into JSON
                data = response.json()

                # Validate API response
                if not isinstance(data, dict) or not data.get("reply"):
                    st.error("Invalid response received from backend.")

                else:
                    answer = data["reply"]

                    # Save assistant response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                    # Display assistant response
                    with st.chat_message("assistant"):
                        st.write(answer)

        except requests.exceptions.Timeout:
            st.error("Request timed out. Please try again.")

        except requests.exceptions.ConnectionError:
            st.error(
                "Cannot connect to FastAPI. "
                "Is your backend running?"
            )

        except requests.exceptions.HTTPError as e:
            st.error(f"Backend returned an HTTP error: {e}")

        except requests.exceptions.RequestException as e:
            st.error(f"API request failed: {e}")

        except ValueError:
            st.error("Backend returned invalid JSON.")


    # # send complete chat history to fastapi
    # response = requests.post(
    #     "http://127.0.0.1:8000/chat",
    #     json={"message": st.session_state.messages}
    # )
    # response.raise_for_status()
    # answer = response.json()['reply']

    # # save gemini response
    # st.session_state.messages.append({
    #     "role":"assistant",
    #     "content": answer
    # })

    # with st.chat_message("assistant"):
    #     st.write(answer)















        # response = requests.post(
        #     "http://127.0.0.1:8000/chat", json={"message":user_input}
        # )

        # answer = response.json()["reply"]

        # # Store assistant response
        # st.session_state.messages.append({
        #     "role":"assistant",
        #     "content":"answer"
        # })
        # with st.chat_message("assistant"):
        #     st.write(answer)
