import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from prompts import TEMPLATES
import time
import streamlit as st

load_dotenv()

MODEL_NAME = "gemini-3.8-flash"


def get_api_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")


def get_model():
    api_key = get_api_key()
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found. Check your .env file or Streamlit secrets.")
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=api_key,
        temperature=0.8,
    )

def extract_text(content):
    """Turn Gemini's response into plain text, whether it's a string or a list of blocks."""
    if isinstance(content, str):
        return content
    parts = []
    for block in content:
        if isinstance(block, dict) and block.get("type") == "text":
            parts.append(block["text"])
        elif isinstance(block, str):
            parts.append(block)
    return "".join(parts)

def generate_one(kind, product, tone, word_count=500, retries=3):
    """Generate one type of content: 'blog', 'social', 'email' or 'ads'."""
    model = get_model()
    prompt = TEMPLATES[kind]
    chain = prompt | model

    for attempt in range(retries):
        try:
            result = chain.invoke(
                {"product": product, "tone": tone, "word_count": word_count}
            )
            return extract_text(result.content)
        except Exception as e:
            if attempt == retries - 1:
                raise
            print(f"Attempt {attempt + 1} failed ({e}). Retrying...")
            time.sleep(3 * (attempt + 1))


def generate_all(product, tone, word_count=500):
    """Generate all four outputs and return them as a dictionary."""
    return {
        kind: generate_one(kind, product, tone, word_count)
        for kind in TEMPLATES
    }