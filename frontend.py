# Setup UI with streamlit

import streamlit as st

st.set_page_config(page_title="Langgraph AI Agent UI", layout="centered")    
st.title("AI Chatbot Agent ")
st.write(" Here you can interact with the AI chatbot and explore its capabilities.")

system_prompt = st.text_area("Define your AI Agent", placeholder="Type your prompt here.",height=100)
model_name_groq = "llama-3.3-70b-versatile"
provider = st.radio("Select LLM Provider", ('Groq'))

if provider == 'Groq':
    model_name = st.selectbox("Select Groq Model", ("llama-3.3-70b-versatile"))

allow_search = st.checkbox("Enable Search Tool", value=False)

user_query = st.text_area("Enter your query", placeholder="Ask a question...",height=150)

api_url = "http://127.0.0.1:8000/chat"

if st.button("Get Response"):
    if user_query.strip():
        import requests

        payload = {
            "model_name": model_name,
            "model_provider": provider.lower(),
            "system_prompt": system_prompt,
            "messages": [user_query],
            "allow_search": allow_search
        }
        response = requests.post(api_url, json=payload)
        if response.status_code == 200:
            response_data = response.json()
            if "error" in response_data:
                st.error(response_data["error"])
            else:
                st.subheader("AI Response")
                st.markdown(f"**Final Response:** {response_data['response']}")



