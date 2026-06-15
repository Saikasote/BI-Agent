import streamlit as st
import pandas as pd
from agent import ask_agent

# 1. Page Configuration (Industry Standard)
st.set_page_config(page_title="AI BI Analyst", page_icon="📊")

st.title("📊 Enterprise BI Agent")
st.markdown("Ask me anything about your `bi_data` warehouse.")

# 2. Session State to persist chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. User Input
if prompt := st.chat_input("E.g., Which region has the highest total revenue?"):
    # Display user message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display agent thinking state
    with st.chat_message("assistant"):
        with st.spinner("Analyzing data..."):
            # Call your agent
            response = ask_agent(prompt)
            st.markdown(response)
    
    # Store agent response
    st.session_state.messages.append({"role": "assistant", "content": response})