import streamlit as st
import uuid
import io
import textwrap

# =====================================
# Yx AI 5.0
# =====================================

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# 初始化
# =====================================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

if "chats" not in st.session_state:
    st.session_state.chats = {}

if "active_chat" not in st.session_state:
    st.session_state.active_chat = None

if "files" not in st.session_state:
    st.session_state.files = {}

def new_chat():
    cid = str(uuid.uuid4())

    st.session_state.chats[cid] = {
        "title": "新对话",
        "messages": []
    }

    st.session_state.active_chat = cid

if not st.session_state.chats:
    new_chat()

if st.session_state.active_chat not in st.session_state.chats:
    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

# =====================================
# 主题
# =====================================

dark = st.session_state.theme == "dark"

if dark:
    BG = "#0E1119"
    SIDE = "#171C28"
    CARD = "#1D2433"
    INPUT = "#202838"
    TEXT = "#F4F6FB"
    MUTED = "#AAB4C5"
    BORDER = "#30394B"
else:
    BG = "#F5F7FC"
    SIDE = "#FFFFFF"
    CARD = "#FFFFFF"
    INPUT = "#EDF1F8"
    TEXT = "#182033"
    MUTED = "#667085"
    BORDER = "#D9DFEA"

ACCENT = "#8378F5"

# =====================================
# HTML 渲染辅助函数
# =====================================

def html(content):
    st.markdown(
        textwrap.dedent(content).strip(),
        unsafe_allow_html=True
    )

# =====================================
# 全局 CSS
# =====================================

css = f"""
<style>

:root {{
    color-scheme: {"dark" if dark else "light"};
}}

html, body, .stApp {{
    background: {BG} !important;
    color: {TEXT} !important;
}}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {{
    background: {BG} !important;
}}

[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {{
    background: {SIDE} !important;
}}

[data-testid="stSidebar"] {{
    border-right: 1px solid {BORDER};
}}

[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {{
    background: {BG} !important;
    background-color: {BG} !important;
}}

[data-testid="stChatInput"] {{
    background: transparent !important;
}}

[data-testid="stChatInput"] > div {{
    background: {INPUT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 15px !important;
}}

[data-testid="stChatInput"] textarea {{
    background: transparent !important;
    color: {TEXT} !important;
}}

[data-testid="stChatInput"] button {{
    color: {TEXT} !important;
}}

[data-testid="stTextInput"] input {{
    background: {INPUT} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 10px !important;
}}

[data-testid="stTextInput"] input::placeholder,
[data-testid="stChatInput"] textarea::placeholder {{
    color: {MUTED} !important;
    opacity: 1 !important;
}}

h1, h2, h3, h4, h5, h6,
p, label {{
    color: {TEXT} !important;
}}

[data-testid="stMarkdownContainer"] {{
    color: {TEXT} !important;
}}

.stButton > button {{
    background: {CARD} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 11px !important;
    min-height: 42px;
    width: 100%;
}}

.stButton > button:hover {{
    border-color: {ACCENT} !important;
    color: {ACCENT} !important;
}}

.stButton > button[kind="primary"] {{
    background: {ACCENT} !important;
    color: white !important;
    border-color: {ACCENT} !important;
}}

.stButton > button p {{
    color: inherit !important;
}}

[data-testid="stChatMessage"] {{
    background: {CARD} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 15px !important;
    padding: 16px !important;
    margin-bottom: 12px;
}}

[data-testid="stExpander"] {{
    background: {CARD} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 12px !important;
}}

[data-testid="stFileUploaderDropzone"] {{
    background: {CARD} !important;
    border: 1px dashed {BORDER} !important;
}}

[data-testid="stCaptionContainer"] {{
    color: {MUTED} !important;
}}

.yx-logo {{
    font-size: 29px;
    font-weight: 800;
    color: {TEXT};
    letter-spacing: -1px;
}}

.yx-subtitle {{
    font-size: 13px;
    color: {MUTED};
    margin-top: 7px;
}}

.yx-hero {{
    text-align: center;
    padding: 55px 10px 40px;
}}

.yx-hero-title {{
    font-size: 48px;
    font-weight: 800;
    color: {TEXT};
    letter-spacing: -2px;
}}

.yx-hero-desc {{
    color: {MUTED};
    font-size: 15px;
    margin-top: 12px;
}}

.yx-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 22px 18px;
    min-height: 125px;
}}

.yx-card-title {{
    font-size: 17px;
    font-weight: 700;
    color: {TEXT};
    margin-bottom: 12px;
}}

.yx-card-desc {{
    font-size: 13px;
    color: {MUTED};
    line-height: 1.7;
}}

.yx-footer {{
    text-align: center;
    color: {MUTED};
    font-size: 12px;
    padding: 25px 0;
}}

@media(max-width:768px) {{
    .yx-hero {{
        padding: 30px 5px;
    }}

    .yx-hero-title {{
        font-size: 35px;
    }}

    .yx-card {{
        padding: 12px;
        min-height: 110px;
    }}
}}

</style>
"""

html(css)

# =====================================
# 文件读取
# =====================================

def read_file(file):

    name = file.name.lower()

    if name.endswith(".pdf"):
        try:
            from pypdf import PdfReader

            reader = PdfReader(
                io.BytesIO(file.getvalue())
            )

            return "\n\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        except Exception as e:
            return "PDF读取失败：" + str(e)

    return file.getvalue().decode(
        "utf-8",
        errors="replace"
    )

# =====================================
# 左侧导航栏
# =====================================

with st.sidebar:

    html("""
    <div class="yx-logo">✦ Yx AI</div>
    <div class="yx-subtitle">
        Your Intelligent Assistant
    </div>
    """)

    st.write("")

    if st.button(
        "＋ 新建对话",
        type="primary",
        use_container_width=True
    ):
        new_chat()
        st.rerun()

    st.divider()

    st.markdown("### 📚 历史对话")

    search = st.text_input(
        "搜索",
        placeholder="搜索历史对话...",
        label_visibility="collapsed"
    )

    for cid, chat_item in reversed(
        list(st.session_state.chats.items())
    ):

        title = chat_item["title"]

        searchable = title + " ".join(
            m["content"]
            for m in chat_item["messages"]
        )

        if search.lower() not in searchable.lower():
            continue

        label = title[:22]

        if cid == st.session_state.active_chat:
            label = "● " + label

        if st.button(
            label,
            key="history_" + cid,
            use_container_width=True
        ):
            st.session_state.active_chat = cid
            st.rerun()

    st.divider()

    st.markdown("### ⚙️ 设置")

    if st.button(
        "☀️ 浅色模式" if dark else "🌙 深色模式",
        use_container_width=True
    ):
        st.session_state.theme = (
            "light" if dark else "dark"
        )
        st.rerun()

    st.divider()

    st.caption("Yx AI · Version 5.0")
    st.caption("Simple Design · Intelligent Assistant")

# =====================================
# 当前聊天
# =====================================

active_id = st.session_state.active_chat

chat = st.session_state.chats[active_id]

messages = chat["messages"]

# =====================================
# 顶部标题
# 已彻底删除重命名和删除按钮
# =====================================

st.markdown(
    "### " + chat["title"]
)

# =====================================
# 欢迎页面
# =====================================

if not messages:

    html("""
    <div class="yx-hero">
        <div class="yx-hero-title">
            ✦ Yx AI
        </div>
        <div class="yx-hero-desc">
            你的专属 AI 工作与创作空间
        </div>
    </div>
    """)

    c1, c2, c3 = st.columns(3)

    with c1:
        html("""
        <div class="yx-card">
            <div class="yx-card-title">
                💡 探索想法
            </div>
            <div class="yx-card-desc">
                整理思路，探索新想法。
            </div>
        </div>
        """)

    with c2:
        html("""
        <div class="yx-card">
            <div class="yx-card-title">
                ✍️ 写作助手
            </div>
            <div class="yx-card-desc">
                写作、翻译、润色与总结。
            </div>
        </div>
        """)

    with c3:
        html("""
        <div class="yx-card">
            <div class="yx-card-title">
                📚 知识助手
            </div>
            <div class="yx-card-desc">
                阅读资料，整理知识。
            </div>
        </div>
        """)

# =====================================
# 显示聊天消息
# =====================================

for message in messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# =====================================
# 文件上传
# =====================================

with st.expander("📎 上传资料"):

    uploaded = st.file_uploader(
        "选择 PDF、TXT、MD 或 CSV 文件",
        type=["pdf", "txt", "md", "csv"],
        key="upload_" + active_id
    )

    if uploaded:

        content = read_file(uploaded)

        st.session_state.files[active_id] = {
            "name": uploaded.name,
            "content": content[:20000]
        }

        st.success("文件读取成功")

        with st.expander("查看文件内容"):
            st.text(content[:3000])

# =====================================
# 聊天输入
# =====================================

prompt = st.chat_input(
    "给 Yx AI 发送消息..."
)

if prompt:

    messages.append({
        "role": "user",
        "content": prompt
    })

    if chat["title"] == "新对话":
        chat["title"] = prompt[:24]

    answer = (
        "你好！我是 Yx AI ✦\n\n"
        "我已经收到你的消息。\n\n"
        "当前版本尚未连接真正的 AI 模型，"
        "现在显示的是演示回复。\n\n"
        "后续可以接入真实 AI 模型，"
        "实现智能问答、写作和文件分析。"
    )

    file_data = st.session_state.files.get(active_id)

    if file_data:

        answer += (
            "\n\n已上传文件："
            + file_data["name"]
        )

        answer += (
            "\n\n文件内容片段：\n\n"
            + file_data["content"][:1200]
        )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

# =====================================
# 页脚
# =====================================

html("""
<div class="yx-footer">
    Yx AI · Version 5.0
    <br>
    Simple Design · Intelligent Experience
</div>
""")
