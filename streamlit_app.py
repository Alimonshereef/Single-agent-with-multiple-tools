import streamlit as st
import csv
import os
import time

from agents import agent

log_file = "chat_logs.csv"

# Create log file if it doesn't exist
if not os.path.exists(log_file):
    with open(log_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Question", "Answer"])

st.set_page_config(
    page_title="Research Assistant Agent",
    layout="wide"
)

st.title("Research Assistant Agent")
st.write("Ask questions from your local markdown documents.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask a question...")

if user_input:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = agent.invoke(
    {
        "messages": st.session_state.messages
    }
)

            answer = response["messages"][-1].content

            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    # Save to CSV
    with open(log_file, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                time.strftime("%Y-%m-%d %H:%M:%S"),
                user_input,
                answer
            ]
        )
