# ============================================================
# app.py – AI Study Sensei 🎓  (FRONTEND)
# ============================================================
# This file contains ONLY the Streamlit UI code.
# All AI / LangChain logic lives in backend.py.
#
# How to run:
#   1. pip install -r requirements.txt
#   2. streamlit run app.py
# ============================================================

import streamlit as st
from backend import build_llm, ask_with_history, convert_history

# ── Page setup ──────────────────────────────────────────────
st.set_page_config(page_title="Study Sensei", page_icon="🎓")

# ── Header ──────────────────────────────────────────────────
st.title("🎓 Study Sensei")
st.write(
    "Your AI-powered study companion. "
    "Ask me to explain **any concept** — I'll break it down with real-world examples, "
    "deep internals, and interview-ready answers."
)

# ── Prompt suggestion chips ──────────────────────────────────
# Give the user quick-start ideas so they know exactly how to trigger
# the full 7-section teaching format.
st.markdown("**💡 Try asking:**")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("Fine-tuning vs Prompting"):
        st.session_state.prefill = "Explain the concept of: Fine-tuning vs Prompt Engineering in LLMs"

with col2:
    if st.button("Explain RAG Pipeline"):
        st.session_state.prefill = "Explain the concept of: Retrieval-Augmented Generation (RAG) pipeline"

with col3:
    if st.button("Explain Vector Databases"):
        st.session_state.prefill = "Explain the concept of: Vector Databases and embeddings in AI systems"
# ── Sidebar: choose your LLM ────────────────────────────────
st.sidebar.header("⚙️ Settings")

llm_choice = st.sidebar.radio(
    "Choose your AI model:",
    ["OpenAI (needs API key)", "Ollama (runs locally, free)"],
)

if llm_choice == "OpenAI (needs API key)":
    api_key = st.sidebar.text_input("OpenAI API Key", type="password")
    model_name = st.sidebar.selectbox("Model", ["gpt-4o-mini", "gpt-3.5-turbo"])
    provider = "openai"
else:
    api_key = None
    model_name = st.sidebar.text_input("Ollama model name", value="llama3")
    provider = "ollama"

# ── Sidebar: usage guide ────────────────────────────────────
st.sidebar.divider()
st.sidebar.markdown(
    """
    ### 📚 How to use
    Type any of these to get the full structured breakdown:

    - `Explain the concept of: [TOPIC]`
    - `Teach me: [TOPIC]`
    - `Help me understand [TOPIC]`

    For follow-ups, just ask naturally:
    - *"Can you give more examples?"*
    - *"What's the difference between X and Y?"*
    """
)

# ── Clear chat button ────────────────────────────────────────
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    if "prefill" in st.session_state:
        del st.session_state.prefill

# ── Session state: store conversation history ────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Display existing chat messages ──────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Handle prefill from quick-start buttons ──────────────────
prefill_value = st.session_state.pop("prefill", "")

# ── Chat input box ───────────────────────────────────────────
question = st.chat_input(
    "Ask me to explain any concept... e.g. 'Explain the concept of: Async/Await'",
)

# If a suggestion button was clicked, treat it as the submitted question
if prefill_value and not question:
    question = prefill_value

if question:
    # 1. Save and display the user's message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    # 2. Convert stored history to LangChain format (exclude the latest message)
    history = convert_history(st.session_state.messages[:-1])

    # 3. Build LLM, call backend, stream the answer
    with st.chat_message("assistant"):
        with st.spinner("📖 Sensei is thinking..."):
            llm = build_llm(provider, model_name, api_key)
            answer = ask_with_history(llm, question, history)
        st.markdown(answer)

    # 4. Save the assistant reply for future context
    st.session_state.messages.append({"role": "assistant", "content": answer})

# ── Footer ───────────────────────────────────────────────────
st.divider()
st.caption(
    "🎓 Study Sensei — Built for deep learning, not shallow answers. "
    "Ask follow-ups like 'Give me a harder example' and I'll remember our conversation!"
)