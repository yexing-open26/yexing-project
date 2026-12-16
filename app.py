import streamlit as st
import uuid
import textwrap
import io

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# 初始化
# ==============================

if "chats" not in st.session_state:
    cid = str(uuid.uuid4())
    st.session_state.chats = {
        cid: {"title": "新对话", "messages": []}
    }
    st.session_state.active_chat = cid

if "active_chat" not in st.session_state:
    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

if "uploaded_text" not in st.session_state:
    st.session_state.uploaded_text = ""

# ==============================
# HTML辅助
# ==============================

def html(content):
    st.markdown(
        textwrap.dedent(content).strip(),
        unsafe_allow_html=True
    )

# ==============================
# 统一UI样式
# ==============================

html("""
<style>

:root {
    --purple: #a58bea;
    --pink: #f5c9dc;
    --blue: #d9e9ff;
    --ink: #353344;
    --muted: #9692a5;
    --glass: rgba(255,255,255,.68);
    --border: rgba(255,255,255,.85);
}

.stApp {
    background:
        radial-gradient(
            circle at 8% 8%,
            #e4caff 0,
            transparent 35%
        ),
        radial-gradient(
            circle at 92% 12%,
            #ffe0e8 0,
            transparent 34%
        ),
        radial-gradient(
            circle at 55% 100%,
            #dceaff 0,
            transparent 42%
        ),
        linear-gradient(
            135deg,
            #f8efff,
            #fdf2f2,
            #edf4ff
        );

    color: var(--ink);
}

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stAppViewContainer"] {
    background: transparent !important;
}

[data-testid="stMain"] {
    background: transparent !important;
}

[data-testid="stSidebar"] {
    background: rgba(255,255,255,.68) !important;
    backdrop-filter: blur(24px);
    border-right: 1px solid white;
}

[data-testid="stSidebarContent"] {
    background: transparent !important;
}

h1, h2, h3, h4, p, label {
    color: #353344 !important;
}

[data-testid="stMarkdownContainer"] {
    color: #353344;
}

.yx-brand {
    font-size: 25px;
    font-weight: 800;
    color: #51466e;
    letter-spacing: -1px;
}

.yx-subtitle {
    color: #9993a8;
    font-size: 12px;
    margin-top: 6px;
}

.yx-section {
    color: #9992a7;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 20px;
}

.yx-hero {
    text-align: center;
    padding: 95px 10px 22px;
}

.yx-orb {
    width: 76px;
    height: 76px;
    margin: auto;
    border-radius: 50%;
    background:
        radial-gradient(
            circle at 30% 25%,
            white,
            #e9d6ff 35%,
            #c6d9ff 65%,
            #f6d6e8
        );
    box-shadow:
        0 12px 35px rgba(164,139,220,.24),
        inset 0 3px 12px white;
    border: 3px solid rgba(255,255,255,.8);
}

.yx-title {
    font-size: 30px;
    font-weight: 650;
    color: #393449;
    margin-top: 22px;
}

.yx-description {
    color: #918ba0;
    font-size: 13px;
    margin-top: 10px;
}

.yx-card {
    background: rgba(255,255,255,.66);
    backdrop-filter: blur(20px);
    border: 1px solid white;
    border-radius: 18px;
    padding: 18px;
    min-height: 100px;
    box-shadow: 0 5px 20px rgba(110,90,140,.04);
}

.yx-card-title {
    color: #514866;
    font-size: 14px;
    font-weight: 650;
}

.yx-card-desc {
    color: #9993a5;
    font-size: 12px;
    line-height: 1.6;
    margin-top: 9px;
}

.stButton > button {
    background: rgba(255,255,255,.75) !important;
    border: 1px solid white !important;
    color: #655875 !important;
    border-radius: 12px !important;
    min-height: 38px;
    transition: .2s;
}

.stButton > button:hover {
    background: white !important;
    border-color: #cbb7f0 !important;
    color: #8e72c6 !important;
    transform: translateY(-1px);
}

.stButton > button p {
    color: inherit !important;
}

[data-testid="stTextInput"] input {
    background: rgba(255,255,255,.85) !important;
    border: 1px solid white !important;
    border-radius: 12px !important;
    color: #514866 !important;
}

[data-testid="stChatInput"] {
    background: transparent !important;
}

[data-testid="stChatInput"] > div {
    background: rgba(255,255,255,.88) !important;
    border: 1px solid white !important;
    border-radius: 18px !important;
    box-shadow: 0 8px 28px rgba(120,100,160,.10);
}

[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #514866 !important;
}

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,.72) !important;
    border: 1px solid white !important;
    border-radius: 16px !important;
    padding: 15px !important;
}

[data-testid="stExpander"] {
    background: rgba(255,255,255,.65) !important;
    border: 1px solid white !important;
    border-radius: 14px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(255,255,255,.7) !important;
    border: 1px dashed #c9b9e5 !important;
    border-radius: 14px !important;
}

.yx-footer {
    text-align: center;
    color: #aaa2b6;
    font-size: 11px;
    padding: 25px;
}

@media(max-width:768px) {
    .yx-hero {
        padding: 40px 5px 20px;
    }

    .yx-title {
        font-size: 25px;
    }

    .yx-orb {
        width: 60px;
        height: 60px;
    }

    .yx-card {
        padding: 12px;
    }
}

</style>
""")

# ==============================
# 侧边导航
# ==============================

with st.sidebar:

    html("""
    <div class="yx-brand">✦ Yx AI</div>
    <div class="yx-subtitle">
        Your Intelligent Assistant
    </div>
    """)

    st.write("")

    if st.button("＋ 新建对话", use_container_width=True):

        cid = str(uuid.uuid4())

        st.session_state.chats[cid] = {
            "title": "新对话",
            "messages": []
        }

        st.session_state.active_chat = cid
        st.session_state.uploaded_text = ""
        st.rerun()

    st.divider()

    html('<div class="yx-section">WORKSPACE</div>')

    if st.button("✦ 新建聊天", use_container_width=True):
        cid = str(uuid.uuid4())
        st.session_state.chats[cid] = {
            "title": "新对话",
            "messages": []
        }
        st.session_state.active_chat = cid
        st.rerun()

    st.button("▧ 图片创作", use_container_width=True)
    st.button("▷ 视频创作", use_container_width=True)

    st.divider()

    html('<div class="yx-section">MY CHATS</div>')

    search = st.text_input(
        "搜索",
        placeholder="搜索历史记录...",
        label_visibility="collapsed"
    )

    for cid, chat in reversed(
        list(st.session_state.chats.items())
    ):

        title = chat["title"]

        if search.lower() not in title.lower():
            continue

        if st.button(
            title[:24],
            key="history_" + cid,
            use_container_width=True
        ):
            st.session_state.active_chat = cid
            st.rerun()

    st.divider()

    html('<div class="yx-section">SETTINGS</div>')

    st.caption("Yx AI · Version 6.0")

    st.caption("简约 · 优雅 · 智能")

# ==============================
# 当前聊天
# ==============================

active_id = st.session_state.active_chat
chat = st.session_state.chats[active_id]
messages = chat["messages"]

# ==============================
# 顶部个人信息
# ==============================

left, right = st.columns([5, 1])

with right:
    st.markdown(
        "<div style='text-align:right;"
        "color:#81768f;font-size:12px;"
        "padding-top:8px'>"
        "✦ Yx AI Pro"
        "</div>",
        unsafe_allow_html=True
    )

# ==============================
# 欢迎页面
# ==============================

if not messages:

    html("""
    <div class="yx-hero">
        <div class="yx-orb"></div>

        <div class="yx-title">
            What would you like help with first?
        </div>

        <div class="yx-description">
            欢迎来到 Yx AI，你的专属智能助手
        </div>
    </div>
    """)

    prompt = st.chat_input(
if not messages:

    html("""
    <div class="yx-tools">
        <div class="yx-tool">💡 创意探索</div>
        <div class="yx-tool">🎨 图片创作</div>
        <div class="yx-tool">🔍 深度研究</div>
        <div class="yx-tool">✍️ 学习助手</div>
    </div>
    """) """)

# ==============================
# 聊天记录
# ==============================

for message in messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==============================
# 文件上传
# ==============================

with st.expander("＋ 上传资料"):

    uploaded = st.file_uploader(
        "上传 PDF、TXT、MD、CSV",
        type=["pdf", "txt", "md", "csv"],
        key="upload_" + active_id
    )

    if uploaded:

        try:

            if uploaded.name.lower().endswith(".pdf"):

                from pypdf import PdfReader

                reader = PdfReader(
                    io.BytesIO(uploaded.getvalue())
                )

                content = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

            else:

                content = uploaded.getvalue().decode(
                    "utf-8",
                    errors="replace"
                )

            st.session_state.uploaded_text = content[:20000]

            st.success("文件读取成功")

        except Exception as e:

            st.error(str(e))

# ==============================
# 聊天输入
# ==============================

prompt = st.chat_input(
    "Ask anything..."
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
        "当前版本的 AI 模型尚未接入，"
        "目前使用的是演示回复。\n\n"
        "后续可以接入真实 AI 模型。"
    )

    if st.session_state.uploaded_text:

        answer += (
            "\n\n文件内容：\n\n"
            + st.session_state.uploaded_text[:1200]
        )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()

# ==============================
# 页脚
# ==============================

html("""
<div class="yx-footer">
    st.caption("✦ Yx AI · Version 6.0")
    <br>
    A Simple and Elegant AI Experience
</div>
""")
.yx-tools {
    display: flex;
    flex-direction: row;
    flex-wrap: nowrap;
    justify-content: center;
    align-items: center;
    gap: 12px;
    width: 100%;
    margin: 10px auto 8px;
}

.yx-tool {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    white-space: nowrap;
    flex: 0 1 auto;
    padding: 9px 18px;
    border-radius: 30px;
    background: rgba(255,255,255,.75);
    border: 1px solid white;
    color: #655875;
    font-size: 13px;
    box-shadow: 0 3px 12px rgba(130,105,170,.06);
}

@media(max-width:600px) {
    .yx-tools {
        justify-content: flex-start;
        gap: 7px;
        overflow-x: auto;
    }

    .yx-tool {
        padding: 8px 11px;
        font-size: 11px;
        flex-shrink: 0;
    }
}
