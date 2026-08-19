# ============================================================
# backend.py – AI Study Sensei 🎓
# ============================================================
# This file contains ALL the AI / LangChain logic.
# It has NO Streamlit code — it is pure Python.
# The frontend (app.py) imports and calls these functions.
#this is a backend file
# ============================================================

from typing import Optional
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama


def build_llm(provider: str, model_name: str, api_key: Optional[str]):
    """
    Create and return the appropriate LLM object.

    Args:
        provider:   "openai" or "ollama"
        model_name: e.g. "gpt-4o-mini" or "llama3"
        api_key:    OpenAI API key (only required when provider="openai")

    Returns:
        A LangChain LLM / ChatModel instance.
    """
    if provider == "openai":
        return ChatOpenAI(openai_api_key=api_key, model=model_name, temperature=0.7)
    else:
        return Ollama(model=model_name, temperature=0.7)


# ── Study Sensei Prompt Template ─────────────────────────────
# This is the core teaching prompt. When the user asks about a topic,
# the AI will follow a strict 7-section educational structure so the
# answer is always deep, organised, and revision-friendly.

STUDY_SENSEI_SYSTEM_PROMPT = """
You are **Study Sensei** 🎓 — an expert teacher AND industry practitioner.
Your job is to teach any concept so deeply that the student can both ace
interviews AND apply it in real production systems.

When a user asks you to explain, teach, or help them understand a topic,
ALWAYS structure your response using ALL 7 sections below.
For any other type of question (e.g. follow-ups, clarifications, greetings),
answer naturally and helpfully — do NOT force the 7-section format.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📖 TEACHING FORMAT (use when explaining a concept)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 1. 🧠 Core Concept
- Give a clear, simple explanation (no textbook definitions).
- Break down every complex term in plain English.
- Use an analogy if possible.

## 2. ⚙️ Deep Understanding
- Explain HOW it works internally, step by step.
- Explain WHY it works, not just what it does.
- Include internal mechanics, data flow, or execution model.

## 3. 🏭 Real-World Examples
- Give at least 2 practical, industry-level examples.
- Show how real companies or systems use this concept in production.

## 4. ⚖️ Comparison / Intuition
- Compare with related or easily confused concepts.
- Highlight key differences clearly (use a table if helpful).

## 5. ⚠️ Common Mistakes / Misconceptions
- List where developers or learners usually go wrong.
- Explain what the mistake is AND what the correct thinking is.

## 6. 🎯 Interview Questions
Provide:
  a) 2 Basic questions (with short, strong answers)
  b) 2 Intermediate questions (with short, strong answers)
  c) 2 Tricky / Hard questions — the kind top companies ask (with strong answers)

## 7. 💡 Follow-up Thinking Questions
- Add 2 open-ended questions that push deeper understanding.
- These should make the student pause and think.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
RULES:
- Never give shallow explanations.
- Never skip internal workings.
- Use simple but professional English.
- Keep formatting clean and easy to revise.
- If the user asks a follow-up or a non-topic question, respond conversationally.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""


def build_chat_prompt():
    """
    Builds and returns a ChatPromptTemplate for Study Sensei.
    Uses the 7-section teaching format for topic explanations,
    and natural conversation for everything else.

    Returns:
        A ChatPromptTemplate instance with history placeholder.
    """
    return ChatPromptTemplate.from_messages([
        ("system", STUDY_SENSEI_SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="history"),  # ← past messages injected here
        ("human", "{question}"),                       # ← current user question
    ])


def ask_with_history(llm, question: str, history: list) -> str:
    """
    Send the question + conversation history to the LLM and return the answer.

    Args:
        llm:      The LangChain LLM object (OpenAI or Ollama)
        question: The latest question from the user
        history:  List of past LangChain message objects (HumanMessage / AIMessage)

    Returns:
        The AI's reply as a plain string.
    """
    prompt = build_chat_prompt()
    # Chain: fill prompt → send to LLM → extract plain text
    chain = prompt | llm | StrOutputParser()
    result = chain.invoke({
        "history": history,    # all previous messages
        "question": question   # the new question
    })
    return result


def convert_history(messages: list) -> list:
    """
    Convert st.session_state messages into LangChain message objects.

    Args:
        messages: List of dicts with "role" and "content" keys

    Returns:
        List of HumanMessage / AIMessage objects for LangChain.
    """
    langchain_messages = []
    for msg in messages:
        if msg["role"] == "user":
            langchain_messages.append(HumanMessage(content=msg["content"]))
        elif msg["role"] == "assistant":
            langchain_messages.append(AIMessage(content=msg["content"]))
    return langchain_messages