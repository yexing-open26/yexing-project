import streamlit as st
import uuid

# =========================
# 页面配置
# =========================

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# 初始化主题
# =========================

if "theme" not in st.session_state:
    st.session_state.theme = "dark"

dark = st.session_state.theme == "dark"

if dark:
    bg = "#10131B"
    panel = "#171C28"
    surface = "#202738"
    text = "#F3F5FA"
    muted = "#AAB3C5"
else:
    bg = "#F5F7FB"
    panel = "#FFFFFF"
    surface = "#EDF1F8"
    text = "#172033"
    muted = "#667085"

accent = "#8B7CFF"

# =========================
# 页面样式
# =========================

st.markdown(f"""
<style>

.stApp {{
    background: {bg};
    color: {text};
}}

[data-testid="stSidebar"] {{
    background: {panel};
    border-right: 1px solid {surface};
}}

h1, h2, h3, p, label {{
    color: {text};
}}

.yx-brand {{
    font-size: 1.7rem;
    font-weight: 800;
    letter-spacing: -1px;
}}

.yx-sub {{
    color: {muted};
    font-size: 14px;
}}

.yx-hero {{
    text-align: center;
    padding: 70px 10px 35px;
}}

.yx-hero h1 {{
    font-size: 45px;
}}

.yx-hero p {{
    color: {muted};
}}

div[data-testid="stChatMessage"] {{
    border: 1px solid {surface};
    border-radius: 16px;
    padding: 15px;
}}

.stButton > button {{
    border-radius: 11px;
    border: 1px solid {surface};
}}

.stChatInput textarea {{
    border-radius: 14px;
}}

</style>
""", unsafe_allow_html=True)

# =========================
# 初始化聊天数据
# =========================

if "chats" not in st.session_state:

    chat_id = str(uuid.uuid4())

    st.session_state.chats = {
        chat_id: {
            "title": "新对话",
            "messages": []
        }
    }

    st.session_state.active_chat = chat_id

# =========================
# 新建对话
# =========================

def new_chat():

    chat_id = str(uuid.uuid4())

    st.session_state.chats[chat_id] = {
        "title": "新对话",
        "messages": []
    }

    st.session_state.active_chat = chat_id

# =========================
# 侧边栏
# =========================

with st.sidebar:

    st.markdown(
        '<div class="yx-brand">✦ Yx AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="yx-sub">你的专属 AI 助手</div>',
        unsafe_allow_html=True
    )

    st.divider()

    if st.button(
        "＋ 新建对话",
        use_container_width=True
    ):
        new_chat()
        st.rerun()

    st.markdown("### 📚 历史对话")

    search = st.text_input(
        "搜索聊天",
        placeholder="输入关键词..."
    )

    chat_items = list(
        st.session_state.chats.items()
    )[::-1]

    for cid, chat in chat_items:

        content = " ".join(
            m["content"]
            for m in chat["messages"]
        )

        if search and search.lower() not in (
            chat["title"] + content
        ).lower():
            continue

        title = chat["title"][:25]

        if cid == st.session_state.active_chat:
            title = "● " + title

        if st.button(
            title,
            key=cid,
            use_container_width=True
        ):
            st.session_state.active_chat = cid
            st.rerun()

    st.divider()

    st.markdown("### 🎨 外观")

    if st.button(
        "切换深色 / 浅色模式",
        use_container_width=True
    ):

        st.session_state.theme = (
            "light" if dark else "dark"
        )

        st.rerun()

    st.divider()

    st.caption("Yx AI · Version 3.0")

# =========================
# 当前聊天
# =========================

active_id = st.session_state.active_chat

chat = st.session_state.chats[active_id]

messages = chat["messages"]

# =========================
# 主界面
# =========================

top1, top2, top3 = st.columns([6, 1, 1])

with top1:
    st.markdown("### " + chat["title"])

with top2:

    if st.button("✏️ 重命名"):

        st.session_state.rename_mode = True

with top3:

    if st.button("🗑️ 删除"):

        if len(st.session_state.chats) > 1:

            del st.session_state.chats[active_id]

            st.session_state.active_chat = next(
                iter(st.session_state.chats)
            )

        else:

            st.session_state.chats[active_id] = {
                "title": "新对话",
                "messages": []
            }

        st.rerun()

# =========================
# 重命名聊天
# =========================

if st.session_state.get("rename_mode", False):

    with st.form("rename_form"):

        new_title = st.text_input(
            "新的聊天名称",
            value=chat["title"]
        )

        save = st.form_submit_button("保存")

        if save:

            chat["title"] = (
                new_title.strip()[:60] or "新对话"
            )

            st.session_state.rename_mode = False

            st.rerun()

# =========================
# 欢迎页面
# =========================

if not messages:

    st.markdown("""
    <div class="yx-hero">

        <h1>✦ Yx AI</h1>

        <p>你的专属 AI 工作与创作空间</p>

    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    col1.info(
        "💡 探索想法\n\n整理思路，寻找答案。"
    )

    col2.info(
        "✍️ 写作助手\n\n写作、翻译、润色。"
    )

    col3.info(
        "📚 知识助手\n\n整理资料，提取重点。"
    )

# =========================
# 显示聊天记录
# =========================

for message in messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =========================
# 文件上传
# =========================

with st.expander("📎 上传资料"):

    uploaded = st.file_uploader(
        "支持 TXT、MD、CSV、PDF",
        type=["txt", "md", "csv", "pdf"]
    )

    if uploaded:

        if uploaded.name.endswith(".pdf"):

            try:

                from pypdf import PdfReader
                import io

                reader = PdfReader(
                    io.BytesIO(uploaded.getvalue())
                )

                content = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

            except Exception:

                content = "PDF 读取失败，请检查文件。"

        else:

            content = uploaded.getvalue().decode(
                "utf-8",
                errors="replace"
            )

        st.session_state.uploaded_text = content[:20000]

        st.success("文件读取成功！")

        st.text(content[:2000])

# =========================
# 消息输入
# =========================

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
        "目前系统已经具备聊天界面、"
        "多会话管理和文件读取演示功能。\n\n"
        "真正的 AI 模型尚未连接，"
        "我们将在后续版本中完成模型接入。"
    )

    if st.session_state.get("uploaded_text"):

        answer += (
            "\n\n已读取的资料内容：\n\n"
            + st.session_state.uploaded_text[:1200]
        )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

# =========================
# 页脚
# =========================

st.caption(
    "Yx AI · 简约科技 · Version 3.0"
)
