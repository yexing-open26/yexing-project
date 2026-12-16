import streamlit as st
import uuid
import io
import json
from datetime import datetime

# ==========================================
# Yx AI 4.0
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

def initialize():

    defaults = {
        "theme": "dark",
        "chats": {},
        "active_chat": None,
        "rename_mode": None,
        "uploaded_files": {},
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    if not st.session_state.chats:
        create_chat()


def create_chat():

    cid = str(uuid.uuid4())

    st.session_state.chats[cid] = {
        "title": "新对话",
        "messages": [],
        "created": datetime.now().isoformat()
    }

    st.session_state.active_chat = cid


initialize()

# ==========================================
# 主题
# ==========================================

dark = st.session_state.theme == "dark"

if dark:

    BG = "#10131B"
    SIDEBAR = "#171C28"
    CARD = "#1D2433"
    INPUT = "#202838"
    TEXT = "#F4F6FB"
    MUTED = "#AAB4C5"
    BORDER = "#30394B"

else:

    BG = "#F5F7FC"
    SIDEBAR = "#FFFFFF"
    CARD = "#FFFFFF"
    INPUT = "#EDF1F8"
    TEXT = "#182033"
    MUTED = "#667085"
    BORDER = "#D9DFEA"

ACCENT = "#8378F5"

# ==========================================
# CSS
# ==========================================

st.markdown(
    f"""
<style>

:root {{
    color-scheme: {"dark" if dark else "light"};
}}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {{
    background-color: {BG} !important;
}}

.stApp {{
    color: {TEXT} !important;
}}

[data-testid="stSidebar"],
[data-testid="stSidebarContent"] {{
    background-color: {SIDEBAR} !important;
}}

[data-testid="stSidebar"] {{
    border-right: 1px solid {BORDER};
}}

[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"] {{
    background-color: {BG} !important;
}}

h1, h2, h3, h4, h5, h6,
p, label,
[data-testid="stMarkdownContainer"] {{
    color: {TEXT};
}}

.yx-logo {{
    font-size: 28px;
    font-weight: 800;
    letter-spacing: -1px;
    color: {TEXT};
}}

.yx-subtitle {{
    font-size: 13px;
    color: {MUTED};
    margin-top: 5px;
}}

.yx-hero {{
    text-align: center;
    padding: 55px 10px 35px;
}}

.yx-hero-title {{
    font-size: 48px;
    font-weight: 800;
    letter-spacing: -2px;
    color: {TEXT};
}}

.yx-hero-description {{
    color: {MUTED};
    font-size: 15px;
    margin-top: 12px;
}}

.yx-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 16px;
    padding: 22px 18px;
    min-height: 135px;
}}

.yx-card-title {{
    font-size: 17px;
    font-weight: 700;
    color: {TEXT};
    margin-bottom: 12px;
}}

.yx-card-description {{
    color: {MUTED};
    font-size: 13px;
    line-height: 1.7;
}}

.stButton > button {{
    background: {CARD} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 11px !important;
    min-height: 40px;
    transition: all .2s ease;
}}

.stButton > button:hover {{
    border-color: {ACCENT} !important;
    color: {ACCENT} !important;
}}

.stButton > button[kind="primary"] {{
    background: {ACCENT} !important;
    color: #FFFFFF !important;
    border-color: {ACCENT} !important;
}}

.stButton > button p {{
    color: inherit !important;
}}

[data-testid="stChatMessage"] {{
    background: {CARD} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 15px !important;
    padding: 15px !important;
    margin-bottom: 12px;
}}

[data-testid="stChatInput"] {{
    background: {BG} !important;
}}

[data-testid="stChatInput"] textarea {{
    background: {INPUT} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 15px !important;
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

[data-testid="stExpander"] {{
    background: {CARD} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 12px !important;
}}

[data-testid="stFileUploaderDropzone"] {{
    background: {CARD} !important;
    border-color: {BORDER} !important;
}}

[data-testid="stCaptionContainer"] {{
    color: {MUTED} !important;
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
        font-size: 34px;
    }}

    .yx-card {{
        min-height: 100px;
        padding: 14px;
    }}

}}

</style>
""",
    unsafe_allow_html=True
)

# ==========================================
# 文件读取
# ==========================================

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

            return f"PDF读取失败：{e}"

    return file.getvalue().decode(
        "utf-8",
        errors="replace"
    )


# ==========================================
# 侧边栏
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="yx-logo">✦ Yx AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="yx-subtitle">'
        'Your Intelligent Assistant'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    if st.button(
        "＋ 新建对话",
        type="primary",
        use_container_width=True
    ):

        create_chat()
        st.rerun()

    st.divider()

    st.markdown("#### 📚 历史对话")

    search = st.text_input(
        "搜索聊天",
        placeholder="搜索历史记录...",
        label_visibility="collapsed"
    )

    chat_items = list(
        st.session_state.chats.items()
    )[::-1]

    for cid, chat in chat_items:

        searchable = chat["title"] + " ".join(
            m["content"]
            for m in chat["messages"]
        )

        if search.lower() not in searchable.lower():
            continue

        title = chat["title"][:24]

        if cid == st.session_state.active_chat:
            title = "● " + title

        if st.button(
            title,
            key="open_" + cid,
            use_container_width=True
        ):

            st.session_state.active_chat = cid
            st.session_state.rename_mode = None
            st.rerun()

    st.divider()

    st.markdown("#### ⚙️ 设置")

    if st.button(
        "☀️ 浅色模式" if dark else "🌙 深色模式",
        use_container_width=True
    ):

        st.session_state.theme = (
            "light" if dark else "dark"
        )

        st.rerun()

    st.divider()

    st.caption("Yx AI · Version 4.0")

    st.caption("简约科技 · Intelligent Assistant")


# ==========================================
# 当前聊天
# ==========================================

active_id = st.session_state.active_chat

chat = st.session_state.chats[active_id]

messages = chat["messages"]


# ==========================================
# 顶部
# ==========================================

col1, col2, col3 = st.columns([6, 1, 1])

with col1:

    st.markdown("### " + chat["title"])

with col2:

    if st.button("✏️ 重命名"):

        st.session_state.rename_mode = active_id
        st.rerun()

with col3:

    if st.button("🗑️ 删除"):

        if len(st.session_state.chats) > 1:

            del st.session_state.chats[active_id]

            st.session_state.uploaded_files.pop(
                active_id,
                None
            )

            st.session_state.active_chat = next(
                iter(st.session_state.chats)
            )

        else:

            chat["messages"] = []
            chat["title"] = "新对话"

        st.session_state.rename_mode = None
        st.rerun()


# ==========================================
# 重命名
# ==========================================

if st.session_state.rename_mode == active_id:

    with st.form("rename_form"):

        new_title = st.text_input(
            "修改对话名称",
            value=chat["title"]
        )

        save = st.form_submit_button("保存名称")

        if save:

            chat["title"] = (
                new_title.strip()[:60] or "新对话"
            )

            st.session_state.rename_mode = None
            st.rerun()


# ==========================================
# 欢迎页面
# ==========================================

if not messages:

    st.markdown(
        """
        <div class="yx-hero">
            <div class="yx-hero-title">
                ✦ Yx AI
            </div>

            <div class="yx-hero-description">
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
                <div class="yx-card-description">
                    整理思路，探索新想法。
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
                <div class="yx-card-description">
                    写作、翻译、润色和总结。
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
                <div class="yx-card-description">
                    阅读资料，整理知识。
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# 显示聊天消息
# ==========================================

for message in messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# 文件上传
# ==========================================

with st.expander("📎 上传文件"):

    uploaded = st.file_uploader(
        "支持 PDF、TXT、MD、CSV",
        type=["pdf", "txt", "md", "csv"],
        key="upload_" + active_id
    )

    if uploaded:

        content = read_file(uploaded)

        st.session_state.uploaded_files[active_id] = {
            "name": uploaded.name,
            "content": content[:20000]
        }

        st.success("文件读取成功！")

        st.text(content[:2000])


# ==========================================
# 聊天输入
# ==========================================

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
        "目前这是 Yx AI 4.0 的界面演示版本，"
        "尚未连接真正的 AI 模型。\n\n"
        "我们正在逐步完善模型接入功能。"
    )

    uploaded_info = st.session_state.uploaded_files.get(
        active_id
    )

    if uploaded_info:

        answer += (
            "\n\n**当前上传文件：** "
            + uploaded_info["name"]
        )

        answer += (
            "\n\n**文件内容片段：**\n\n"
            + uploaded_info["content"][:1200]
        )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()


# ==========================================
# 导出聊天
# ==========================================

if messages:

    export_data = {
        "title": chat["title"],
        "messages": messages
    }

    st.download_button(
        "⬇️ 导出聊天记录",
        data=json.dumps(
            export_data,
            ensure_ascii=False,
            indent=2
        ),
        file_name="yx_ai_chat.json",
        mime="application/json"
    )


# ==========================================
# 页脚
# ==========================================

st.markdown(
    """
    <div class="yx-footer">
        Yx AI · Version 4.0
        <br>
        Simple Design · Intelligent Experience
    </div>
    """,
    unsafe_allow_html=True
)
