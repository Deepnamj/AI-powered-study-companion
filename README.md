# AI-powered-study-companion
# 🎓 Study Sensei — AI-Powered Study Helper

> **Not just answers. Deep understanding.**
> Study Sensei is a conversational AI tutor that explains any concept the way an expert teacher *and* industry practitioner would — with real-world examples, internal mechanics, and interview-ready breakdowns.

---

## 📸 What It Does

When you ask Study Sensei to explain a topic, it doesn't give you a Wikipedia summary. It gives you a **structured, 7-section deep dive**:

| # | Section | What you get |
|---|---------|-------------|
| 1 | 🧠 Core Concept | Plain-English explanation, no jargon |
| 2 | ⚙️ Deep Understanding | Internal step-by-step mechanics |
| 3 | 🏭 Real-World Examples | How real companies use this in production |
| 4 | ⚖️ Comparison / Intuition | Differences from related concepts |
| 5 | ⚠️ Common Mistakes | Where developers usually go wrong |
| 6 | 🎯 Interview Questions | Basic → Intermediate → Hard (with answers) |
| 7 | 💡 Follow-up Thinking | Questions that push deeper understanding |

For follow-up messages and casual questions, it responds naturally — the structured format only kicks in when you're learning a concept.

---

## 🗂️ Project Structure

```
.
├── app.py          # Streamlit frontend — UI only, no AI logic
├── backend.py      # LangChain backend — all AI logic, no Streamlit
└── README.md       # You are here
```

**Why two files?**
Keeping UI and AI logic separate makes both easier to read, test, and swap out. You can change the frontend framework or the LLM provider without touching the other file.

---

## ⚡ Quick Start

### 1. Install dependencies

```bash
pip install streamlit langchain langchain-openai langchain-community
```

### 2. Run the app

```bash
streamlit run app.py
```

### 3. Choose your AI model in the sidebar

| Option | What you need |
|--------|--------------|
| **OpenAI** | An API key from [platform.openai.com](https://platform.openai.com) |
| **Ollama** (free, local) | [Ollama](https://ollama.com) installed + `ollama serve` running |

---

## 🔑 OpenAI Setup

1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create a new secret key
3. Paste it into the **OpenAI API Key** field in the sidebar

> ⚠️ Never hardcode your API key in source code. The sidebar text input keeps it out of your files.

---

## 🦙 Ollama Setup (Free & Local)

Ollama lets you run LLMs on your own machine — no API key, no cost.

```bash
# 1. Install Ollama
# → https://ollama.com/download

# 2. Pull a model (one-time download)
ollama pull llama3

# 3. Start the local server
ollama serve
```

Then in the app sidebar, select **Ollama** and enter `llama3` as the model name.

**Other models you can use:** `mistral`, `phi3`, `gemma2`, `codellama`

---

## 💬 How to Use

### Trigger the full 7-section teaching format

```
Explain the concept of: Recursion
Teach me: The CAP Theorem
Help me understand: Async/Await in JavaScript
Explain the concept of: Docker vs Virtual Machines
```

### Ask follow-ups naturally

```
Can you give me a harder example?
What's the difference between X and Y?
Can you explain that part again more simply?
Summarise the interview questions only.
```

Study Sensei remembers your full conversation, so context carries across messages.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | [Streamlit](https://streamlit.io) |
| AI Orchestration | [LangChain](https://python.langchain.com) |
| Cloud LLM | OpenAI GPT-4o-mini / GPT-3.5-turbo |
| Local LLM | Ollama (Llama 3, Mistral, etc.) |
| Output Parsing | LangChain `StrOutputParser` |
| Memory | `st.session_state` + `MessagesPlaceholder` |

---

## 🧩 Key Code Concepts

### `backend.py`

- **`build_llm()`** — Factory function that returns either a `ChatOpenAI` or `Ollama` object depending on user choice.
- **`STUDY_SENSEI_SYSTEM_PROMPT`** — The master prompt that defines the AI's teaching personality and enforces the 7-section format.
- **`build_chat_prompt()`** — Wraps the system prompt + conversation history + latest question into a `ChatPromptTemplate`.
- **`ask_with_history()`** — Builds the LangChain chain (`prompt | llm | parser`) and invokes it.
- **`convert_history()`** — Converts Streamlit's `{"role", "content"}` dicts into LangChain `HumanMessage` / `AIMessage` objects.

### `app.py`

- **`st.session_state.messages`** — Persists the conversation across Streamlit reruns.
- **Quick-start buttons** — Pre-fill the chat input with example prompts so users can see the format immediately.
- **Sidebar usage guide** — Reminds users of the trigger phrases.

---

## 📦 Full Requirements

```
streamlit
langchain
langchain-openai
langchain-community
openai
```

Save as `requirements.txt` and install with:

```bash
pip install -r requirements.txt
```

---

## 🚀 Extending the Project

Some ideas to take this further:

- **Add a topic history sidebar** — list every concept the user has studied in the session
- **Export to PDF** — let users save a concept breakdown as a study sheet
- **Quiz mode** — after explaining a topic, automatically quiz the user on it
- **Difficulty selector** — beginner / intermediate / advanced explanation depth
- **Custom persona** — let users pick a teaching style (Socratic, concise, story-based)

---

## 📄 License

MIT — free to use, modify, and build on.
