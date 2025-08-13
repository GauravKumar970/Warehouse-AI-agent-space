import streamlit as st
from agent import SmartWarehouseAgent

agent = SmartWarehouseAgent("data.csv")

st.set_page_config(page_title="Smart Space Management Agent", layout="wide")

st.title("🤖 Smart Space Management Agent")
st.subheader("AI-Driven Warehouse Space Optimization")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f"**You:** {message['content']}")
    else:
        st.markdown(f"**Agent:** {message['content']}")

if prompt := st.chat_input("Ask a question (e.g., 'inventory consolidation', 'abc prioritization', 'show slow-moving items', 'space utilization')"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.spinner("Thinking..."):
        response = agent.process_query(prompt)
    st.session_state.messages.append({"role": "agent", "content": response})
    st.rerun()
