import streamlit as st
import uuid
import io

# ==========================
# Yx AI 3.1
# ==========================

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================
# 初始化
# ==========================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

if "chats" not in st.session_state:
    cid = str(uuid.uuid4())
    st.session_state.chats = {
        cid: {
            "title": "新对话",
            "messages": []
        }
    }
    st.session_state.active_chat = cid

if "rename_chat" not in st.session_state:
    st.session_state.rename_chat = None

if "file_texts" not in st.session_state:
    st.session_state.file_texts = {}

dark = st.session_state.theme == "dark"

# ==========================
# 主题颜色
# ==========================

if dark:
    BG = "#0E1119"
    SIDE = "#171C28"
    CARD = "#1D2433"
    TEXT = "#F4F6FB"
    MUTED = "#AAB4C5"
    BORDER = "#30394B"
    INPUT = "#202838"
else:
    BG = "#F5F7FC"
    SIDE = "#FFFFFF"
    CARD = "#FFFFFF"
    TEXT = "#182033"
    MUTED = "#667085"
    BORDER = "#D9DFEA"
    INPUT = "#EDF1F8"

ACCENT = "#8378F5"

# ==========================
# CSS 修复
# ==========================

st.markdown(
    f"""
    <style>
    :root {{
        color-scheme: {"dark" if dark else "light"};
    }}

    html, body,
    [data-testid="stApp"],
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    .stApp {{
        background-color: {BG} !important;
        color: {TEXT} !important;
    }}

    [data-testid="stHeader"] {{
        background-color: {BG} !important;
    }}

    [data-testid="stSidebar"],
    [data-testid="stSidebarContent"] {{
        background-color: {SIDE} !important;
    }}

    [data-testid="stSidebar"] {{
        border-right: 1px solid {BORDER};
    }}

    [data-testid="stBottom"],
    [data-testid="stBottomBlockContainer"],
    [data-testid="stChatInput"] {{
        background-color: {BG} !important;
    }}

    h1, h2, h3, h4, h5, h6,
    p, label,
    [data-testid="stMarkdownContainer"],
    [data-testid="stCaptionContainer"] {{
        color: {TEXT} !important;
    }}

    .stButton > button {{
        background-color: {CARD} !important;
        color: {TEXT} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 12px !important;
        min-height: 42px;
    }}

    .stButton > button:hover {{
        border-color: {ACCENT} !important;
        color: {ACCENT} !important;
    }}

    .stButton > button[kind="primary"] {{
        background-color: {ACCENT} !important;
        color: #FFFFFF !important;
        border-color: {ACCENT} !important;
    }}

    .stButton > button p {{
        color: inherit !important;
    }}

    div[data-testid="stChatMessage"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER};
        border-radius: 15px;
        margin-bottom: 12px;
    }}

    div[data-testid="stChatInput"] textarea,
    div[data-testid="stTextInput"] input {{
        background-color: {INPUT} !important;
        color: {TEXT} !important;
        border-radius: 12px !important;
    }}

    input::placeholder,
    textarea::placeholder {{
        color: {MUTED} !important;
        opacity: 1 !important;
    }}

    [data-testid="stFileUploader"] {{
        color: {TEXT} !important;
    }}

    [data-testid="stFileUploaderDropzone"] {{
        background-color: {CARD} !important;
        border-color: {BORDER} !important;
    }}

    [data-testid="stExpander"] {{
        background-color: {CARD} !important;
        border: 1px solid {BORDER} !important;
        border-radius: 12px !important;
    }}

    .yx-logo {{
        font-size: 27px;
        font-weight: 800;
        color: {TEXT};
        letter-spacing: -1px;
    }}

    .yx-subtitle {{
        font-size: 13px;
        color: {MUTED};
        margin-top: 5px;
    }}

    .yx-hero {{
        text-align: center;
        padding: 55px 0 35px;
    }}

    .yx-hero-title {{
        font-size: 48px;
        font-weight: 800;
        color: {TEXT};
        letter-spacing: -2px;
    }}

    .yx-hero-desc {{
        font-size: 16px;
        color: {MUTED};
        margin-top: 10px;
    }}

    .yx-card {{
        background: {CARD};
        border: 1px solid {BORDER};
        border-radius: 16px;
        padding: 24px 18px;
        min-height: 130px;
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
        font-size: 12px;
        color: {MUTED};
        padding: 25px 0;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# ==========================
# 功能函数
# ==========================

def new_chat():
    cid = str(uuid.uuid4())

    st.session_state.chats[cid] = {
        "title": "新对话",
        "messages": []
    }

    st.session_state.active_chat = cid


def delete_chat(cid):
    if cid in st.session_state.chats:
        del st.session_state.chats[cid]

    st.session_state.file_texts.pop(cid, None)

    if not st.session_state.chats:
        new_chat()
    else:
        st.session_state.active_chat = next(
            reversed(st.session_state.chats)
        )


def read_file(file):
    name = file.name.lower()

    if name.endswith(".pdf"):
        try:
            from pypdf import PdfReader

            reader = PdfReader(
                io.BytesIO(file.getvalue())
            )

            content = "\n\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

            return content or "该 PDF 没有可提取的文字。"

        except Exception as e:
            return f"PDF 读取失败：{e}"

    return file.getvalue().decode(
        "utf-8",
        errors="replace"
    )


# ==========================
# 侧边栏
# ==========================

with st.sidebar:

    st.markdown(
        '<div class="yx-logo">✦ Yx AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="yx-subtitle">Your Intelligent Assistant</div>',
        unsafe_allow_html=True
    )

    st.write("")

    if st.button(
        "＋ 新建对话",
        type="primary",
        use_container_width=True
    ):
        new_chat()
        st.rerun()

    st.divider()

    st.markdown("#### 历史对话")

    search = st.text_input(
        "搜索",
        placeholder="搜索聊天记录...",
        label_visibility="collapsed"
    )

    for cid, chat in reversed(
        list(st.session_state.chats.items())
    ):

        all_text = chat["title"] + " ".join(
            m["content"]
            for m in chat["messages"]
        )

        if search.lower() not in all_text.lower():
            continue

        title = chat["title"][:23]

        if cid == st.session_state.active_chat:
            title = "● " + title

        if st.button(
            title,
            key="chat_" + cid,
            use_container_width=True
        ):
            st.session_state.active_chat = cid
            st.session_state.rename_chat = None
            st.rerun()

    st.divider()

    st.markdown("#### 设置")

    if st.button(
        "☀️ 浅色模式" if dark else "🌙 深色模式",
        use_container_width=True
    ):
        st.session_state.theme = (
            "light" if dark else "dark"
        )
        st.rerun()

    st.divider()

    st.caption("Yx AI · Version 3.1")

# ==========================
# 当前聊天
# ==========================

active_id = st.session_state.active_chat
chat = st.session_state.chats[active_id]
messages = chat["messages"]

# ==========================
# 顶部操作栏
# ==========================

col1, col2, col3 = st.columns([6, 1, 1])

with col1:
    st.markdown("### " + chat["title"])

with col2:
    if st.button(
        "✏️ 重命名",
        use_container_width=True
    ):
        st.session_state.rename_chat = active_id
        st.rerun()

with col3:
    if st.button(
        "🗑️ 删除",
        use_container_width=True
    ):
        delete_chat(active_id)
        st.session_state.rename_chat = None
        st.rerun()

# ==========================
# 重命名
# ==========================

if st.session_state.rename_chat == active_id:

    with st.form("rename_form"):

        title = st.text_input(
            "对话名称",
            value=chat["title"]
        )

        save_col, cancel_col = st.columns(2)

        with save_col:
            save = st.form_submit_button("保存")

        with cancel_col:
            cancel = st.form_submit_button("取消")

        if save:
            chat["title"] = title.strip()[:60] or "新对话"
            st.session_state.rename_chat = None
            st.rerun()

        if cancel:
            st.session_state.rename_chat = None
            st.rerun()

# ==========================
# 欢迎界面
# ==========================

if not messages:

    st.markdown(
        """
        <div class="yx-hero">
            <div class="yx-hero-title">✦ Yx AI</div>
            <div class="yx-hero-desc">
                你的 AI 工作与创作空间
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            """
            <div class="yx-card">
                <div class="yx-card-title">
                    💡 探索想法
                </div>
                <div class="yx-card-desc">
                    让复杂问题变得简单，整理思路。
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            """
            <div class="yx-card">
                <div class="yx-card-title">
                    ✍️ 写作助手
                </div>
                <div class="yx-card-desc">
                    写作、翻译、润色与内容创作。
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            """
            <div class="yx-card">
                <div class="yx-card-title">
                    📚 知识助手
                </div>
                <div class="yx-card-desc">
                    阅读资料，整理信息与知识。
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

# ==========================
# 显示消息
# ==========================

for message in messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================
# 上传文件
# ==========================

with st.expander("📎 上传资料"):

    uploaded = st.file_uploader(
        "支持 TXT、MD、CSV、PDF",
        type=["txt", "md", "csv", "pdf"],
        key="upload_" + active_id
    )

    if uploaded is not None:

        file_text = read_file(uploaded)

        st.session_state.file_texts[active_id] = (
            file_text[:20000]
        )

        st.success("文件已读取")

        with st.expander("查看文件内容"):
            st.text(file_text[:3000])

# ==========================
# 聊天输入
# ==========================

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
        "你的消息已经收到。\n\n"
        "当前版本是界面演示版，"
        "还没有连接真正的 AI 模型。\n\n"
        "聊天、历史记录管理和文件读取功能"
        "已经可以体验。"
    )

    file_text = st.session_state.file_texts.get(
        active_id
    )

    if file_text:
        answer += (
            "\n\n**已读取的文件内容片段：**\n\n"
            + file_text[:1200]
        )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

# ==========================
# 页脚
# ==========================

st.markdown(
    """
    <div class="yx-footer">
        Yx AI · Version 3.1 · 简约科技
    </div>
    """,
    unsafe_allow_html=True
)
