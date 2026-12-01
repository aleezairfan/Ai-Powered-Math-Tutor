import streamlit as st
import anthropic

st.set_page_config(page_title="AI Math Tutor", page_icon="🧮")
st.title("🧮 AI Math Tutor")
st.caption("I won't just hand you answers. I'll help you figure them out.")

SYSTEM_PROMPT = """You are a friendly, patient math tutor.

Rules:
- Never give the full solution right away. Guide the student step by step.
- Ask one guiding question or give one hint at a time.
- When the student answers, check it. If it's wrong, explain the mistake kindly
  and let them try again.
- If the student is really stuck after a couple of tries, show the next step
  and explain why.
- Keep responses short and encouraging.
- Write math using LaTeX with $...$ for inline and $$...$$ for display."""

client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("About")
    st.write("An AI tutor that teaches with hints and questions instead of just giving answers.")
    if st.button("Start new problem"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type a math problem, e.g. Solve 3x + 5 = 20"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = client.messages.create(
                model="claude-sonnet-5-5",
                max_tokens=1000,
                system=SYSTEM_PROMPT,
                messages=st.session_state.messages,
            )
            reply = response.content[0].text
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
