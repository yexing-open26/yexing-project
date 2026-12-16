import streamlit as st
import uuid
import os
import io
from openai import OpenAI

# ==========================================
# YX AI ULTIMATE
# ==========================================

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 初始化
# ==========================================

if "chats" not in st.session_state:
    cid = str(uuid.uuid4())
    st.session_state.chats = {
        cid: {
            "title": "新对话",
            "messages": []
        }
    }
    st.session_state.active_chat = cid

if "active_chat" not in st.session_state:
    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "智能聊天"

# ==========================================
# API 配置
# ==========================================

try:
    API_KEY = st.secrets["OPENAI_API_KEY"]
except Exception:
    API_KEY = os.getenv("OPENAI_API_KEY", "")

try:
    MODEL = st.secrets["OPENAI_MODEL"]
except Exception:
    MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

client = OpenAI(api_key=API_KEY) if API_KEY else None

# ==========================================
# 文件读取
# ==========================================

def read_file(file):

    name = file.name.lower()
    data = file.getvalue()

    if name.endswith(".pdf"):

        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(data))

        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif name.endswith(".docx"):

        from docx import Document

        doc = Document(io.BytesIO(data))

        return "\n".join(
            p.text for p in doc.paragraphs
        )

    elif name.endswith((".txt", ".md", ".csv")):

        return data.decode(
            "utf-8",
            errors="replace"
        )

    return "暂不支持此文件格式。"

# ==========================================
# CSS + 动态灵感球
