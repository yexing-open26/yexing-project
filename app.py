import streamlit as st
import uuid
import textwrap
import io

# =====================================
# Yx AI CONFIG
# =====================================

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# SESSION
# =====================================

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

if "uploaded_text" not in st.session_state:
    st.session_state.uploaded_text = ""


def html(content):
    st.markdown(
        textwrap.dedent(content).strip(),
        unsafe_allow_html=True
    )


# =====================================
# GLOBAL CSS
# =====================================

html("""
<style>

:root {
    --purple: #a78bfa;
    --pink: #f5c9df;
    --blue: #dce9ff;
    --ink: #49415e;
    --muted: #9991aa;
}

.stApp {
    background:
        radial-gradient(
            circle at 10% 10%,
            #e9d7ff 0,
            transparent 38%
        ),
        radial-gradient(
            circle at 95% 10%,
            #ffe0eb 0,
            transparent 38%
        ),
        radial-gradient(
            circle at 50% 100%,
            #dceaff 0,
            transparent 45%
        ),
        linear-gradient(
            135deg,
            #fbf5ff,
            #fff5f6,
            #f0f5ff
        );
    color: var(--ink);
}

/* HEADER */

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: transparent !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: rgba(255,255,255,.66) !important;
    backdrop-filter: blur(25px);
    border-right: 1px solid rgba(255,255,255,.9);
}

[data-testid="stSidebarContent"] {
    background: transparent !important;
}

/* BRAND */

.yx-brand {
    font-size: 30px;
    font-weight: 900;
    letter-spacing: -1.5px;
    color: #574675;
    margin-bottom: 4px;
}

.yx-subtitle {
    color: #a39aae;
    font-size: 12px;
    letter-spacing: .5px;
}

/* SECTION */

.yx-section {
    font-size: 11px;
    font-weight: 750;
    letter-spacing: 2px;
    color: #aaa0b7;
    margin: 20px 0 12px;
}

/* HERO */

.yx-hero {
    text-align: center;
    padding: 75px 10px 24px;
}

/* BRAND TITLE */

.yx-logo-title {
    font-size: 46px;
    font-weight: 900;
    letter-spacing: -2px;
    color: #574675;
    margin: 12px 0 4px;

    text-shadow:
        0 5px 22px rgba(135,105,180,.15);

    animation: brandIn 1s ease;
}

.yx-logo-sub {
    font-size: 10px;
    font-weight: 650;
    letter-spacing: 4px;
    color: #a59ab5;
    margin-bottom: 35px;
}

/* ANIMATED ORB */

.yx-orb-wrap {
    position: relative;
    width: 100px;
    height: 100px;
    margin: 0 auto 12px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.yx-orb {
    width: 68px;
    height: 68px;
    border-radius: 50%;

    background:
        radial-gradient(
            circle at 30% 25%,
            white 0,
            #f2e5ff 25%,
            #d8d8ff 55%,
            #efcce7 85%
        );

    box-shadow:
        0 0 25px rgba(185,155,240,.35),
        0 12px 35px rgba(160,130,220,.22),
        inset 0 4px 12px white;

    animation: orbFloat 4s ease-in-out infinite;
}

.yx-orb-wrap::before {
    content: "";
    position: absolute;
    width: 96px;
    height: 96px;
    border-radius: 50%;
    border: 1px solid rgba(185,155,235,.28);
    animation: orbRotate 9s linear infinite;
}

.yx-orb-wrap::after {
    content: "";
    position: absolute;
    width: 112px;
    height: 112px;
    border-radius: 50%;
    border: 1px solid rgba(245,190,220,.25);
    animation: orbPulse 3s ease-in-out infinite;
}

/* ANIMATIONS */

@keyframes orbFloat {
    0%, 100% {
        transform: translateY(0) scale(1);
    }
    50% {
        transform: translateY(-10px) scale(1.04);
    }
}

@keyframes orbRotate {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}

@keyframes orbPulse {
    0%, 100% {
        transform: scale(.92);
        opacity: .35;
    }
    50% {
        transform: scale(1.08);
        opacity: .85;
    }
}

@keyframes brandIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* WELCOME TEXT */

.yx-title {
    font-size: 27px;
    font-weight: 700;
    color: #514763;
    margin-top: 15px;
}

.yx-description {
    font-size: 13px;
    color: #a19aaa;
    margin-top: 12px;
}

/* FEATURE CARDS */

.yx-card {
    background: rgba(255,255,255,.58);
    backdrop-filter: blur(18px);

    border: 1px solid rgba(255,255,255,.9);
    border-radius: 17px;

    padding: 13px 12px;
    min-height: 75px;

    box-shadow:
        0 5px 18px rgba(120,100,150,.045);

    transition: all .25s ease;
}

.yx-card:hover {
    transform: translateY(-4px);
    background: rgba(255,255,255,.9);
    box-shadow:
        0 10px 25px rgba(150,120,190,.12);
}

.yx-card-title {
    color: #655475;
    font-size: 13px;
    font-weight: 750;
}

.yx-card-desc {
    color: #a49aaf;
    font-size: 11px;
    margin-top: 7px;
}

/* BUTTONS */

.stButton > button {
    background: rgba(255,255,255,.68) !important;
    border: 1px solid rgba(255,255,255,.95) !important;
    border-radius: 13px !important;
    color: #675779 !important;
    min-height: 39px;
    transition: .2s;
}

.stButton > button:hover {
    background: white !important;
    border-color: #c9b4ed !important;
    transform: translateY(-1px);
}

.stButton > button p {
    color: inherit !important;
}

/* INPUT */

[data-testid="stTextInput"] input {
    background: rgba(255,255,255,.8) !important;
    border: 1px solid white !important;
    border-radius: 13px !important;
    color: #554967 !important;
}

/* CHAT INPUT */

[data-testid="stChatInput"] {
    background: transparent !important;
}

[data-testid="stChatInput"] > div {
    background: rgba(255,255,255,.92) !important;
    border: 1px solid white !important;
    border-radius: 19px !important;

    box-shadow:
        0 8px 28px rgba(130,105,170,.10);
}

[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #514866 !important;
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,.68) !important;
    border: 1px solid white !important;
    border-radius: 16px !important;
    padding: 15px !important;
}

/* FILE UPLOAD */

[data-testid="stExpander"] {
    background: rgba(255,255,255,.6) !important;
    border: 1px solid white !important;
    border-radius: 15px !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: rgba(255,255,255,.75) !important;
    border: 1px dashed #c8b8e7 !important;
    border-radius: 14px !important;
}

/* FOOTER */

.yx-footer {
    text-align: center;
    color: #aaa0b5;
    font-size: 10px;
    padding: 25px;
}

/* MOBILE */

@media(max-width:768px) {

    .yx-hero {
        padding: 40px 5px 20px;
    }

    .yx-logo-title {
        font-size: 38px;
    }

    .yx-title {
        font-size: 21px;
    }

    .yx-card {
        padding: 10px;
    }

    .yx-card-desc {
        font-size: 10px;
    }
}

</style>
""")


# =====================================
# SIDEBAR
# =====================================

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

    for cid, item in reversed(
        list(st.session_state.chats.items())
    ):

        title = item["title"]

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

    st.caption("✦ Yx AI · Version 7.0")
    st.caption("简约 · 优雅 · 智能")


# =====================================
# CURRENT CHAT
# =====================================

active_id = st.session_state.active_chat

chat = st.session_state.chats[active_id]

messages = chat["messages"]


# =====================================
# TOP BRAND
# =====================================

left, right = st.columns([5, 1])

with right:

    st.markdown(
        """
        <div style="
            text-align:right;
            color:#9989ad;
            font-size:12px;
            padding-top:10px;
            font-weight:600;
        ">
            ✦ Yx AI Pro
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================
# WELCOME PAGE
# =====================================

if not messages:

    html("""
    <div class="yx-hero">

        <div class="yx-orb-wrap">
            <div class="yx-orb"></div>
        </div>

        <div class="yx-logo-title">
            ✦ Yx AI
        </div>

        <div class="yx-logo-sub">
            YOUR INTELLIGENT ASSISTANT
        </div>

        <div class="yx-title">
            What would you like help with first?
        </div>

        <div class="yx-description">
            欢迎来到 Yx AI，你的专属智能助手
        </div>

    </div>
    """)

    # 四个横向功能模块

    c1, c2, c3, c4 = st.columns(4)

    features = [
        ("✦ 创意探索", "探索灵感与新想法"),
        ("▧ 图片创作", "视觉创意与设计"),
        ("⌕ 深度研究", "分析与知识整理"),
        ("✎ 学习助手", "学习、写作与翻译")
    ]

    for col, feature in zip(
        [c1, c2, c3, c4],
        features
    ):

        with col:

            html(f"""
            <div class="yx-card">

                <div class="yx-card-title">
                    {feature[0]}
                </div>

                <div class="yx-card-desc">
                    {feature[1]}
                </div>

            </div>
            """)


# =====================================
# CHAT HISTORY
# =====================================

for message in messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# =====================================
# FILE UPLOAD
# =====================================

with st.expander("＋ 上传资料"):

    uploaded = st.file_uploader(
        "上传 PDF、TXT、MD、CSV 文件",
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

            st.success("资料读取成功！")

        except Exception as e:

            st.error(f"文件读取失败：{e}")


# =====================================
# CHAT INPUT
# =====================================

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
        "目前使用演示回复，尚未连接真实 AI 模型。"
    )

    if st.session_state.uploaded_text:

        answer += (
            "\n\n已上传资料的部分内容：\n\n"
            + st.session_state.uploaded_text[:1200]
        )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()


# =====================================
# FOOTER
# =====================================

html("""
<div class="yx-footer">

    ✦ Yx AI · Version 7.0

    <br><br>

    A Simple and Elegant AI Experience

</div>
""")
