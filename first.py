import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="Basic AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Basic AI Chatbot")
st.caption("Ask me anything!")

# Connect to OpenRouter
client = OpenAI(
    api_key=st.secrets.get("OPENROUTER_API_KEY", ""),
    base_url="https://openrouter.ai/api/v1"
)

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful and friendly AI assistant."
        }
    ]

# Display previous messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Accept user question
if prompt := st.chat_input("Type your message here..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="openrouter/free",
                    messages=st.session_state.messages
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")