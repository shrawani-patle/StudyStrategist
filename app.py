import streamlit as st
from agent import new_chat
from planner import load_json

st.set_page_config(page_title="PrepPilot", page_icon="📚")
st.title("📚 Study Strategist")
st.caption("Your AI study planning assistant")

if "chat" not in st.session_state:
    st.session_state.chat = new_chat()
    st.session_state.messages = []

# Sidebar: your plan
with st.sidebar:
    st.header("Your plan (next 5 days)")
    plan = load_json("plan.json", [])
    if not plan:
        st.write("No plan yet. Run plan_input.py and planner.py first.")
    for item in plan[:5]:
        st.subheader(item["date"])
        for task in item["tasks"]:
            st.write("•", task)

# Show the conversation so far
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.write(m["content"])

# New message
prompt = st.chat_input("Ask me about your plan...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                reply = st.session_state.chat.send_message(prompt).text
            except Exception as e:
                reply = f"Problem: {e}"
        reply = reply or "(No reply, please try again.)"
        st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()