import os
import uuid
import io
import html
import streamlit as st
from openai import OpenAI

# ==========================================
# Yx AI 9.0
# ==========================================

st.set_page_config(
    page_title="Yx AI",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODES = {
    "智能聊天": "请作为可靠、友好、清晰的通用 AI 助手回答问题。",
    "创意探索": "帮助用户探索创意、发散思路，给出具体可执行的方案。",
    "图片创作": "帮助用户设计图片主题、构图、色彩和图片生成提示词。",
    "深度研究": "深入分析问题，区分事实、推断和不确定内容。",
    "学习助手": "作为耐心的学习助手，循序渐进地解释知识。"
}

SUPPORTED_TYPES = ["pdf", "txt", "md", "csv", "docx"]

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

if not st.session_state.chats:
    cid = str(uuid.uuid4())
    st.session_state.chats[cid] = {
        "title": "新对话",
        "messages": []
    }
    st.session_state.active_chat = cid

if st.session_state.get("active_chat") not in st.session_state.chats:
    st.session_state.active_chat = next(
        iter(st.session_state.chats)
    )

if "mode_choice" not in st.session_state:
    st.session_state.mode_choice = "智能聊天"

# ==========================================
# API 配置
# ==========================================

def get_secret(name, default=""):
    try:
        value = st.secrets.get(name, default)
        return str(value).strip() if value else default
    except Exception:
        return os.getenv(name, default).strip()


API_KEY = get_secret("OPENAI_API_KEY")
MODEL = get_secret("OPENAI_MODEL", "gpt-4o-mini")
BASE_URL = get_secret("OPENAI_BASE_URL")


def make_client():
    if not API_KEY:
        return None

    config = {"api_key": API_KEY}

    if BASE_URL:
        config["base_url"] = BASE_URL

    return OpenAI(**config)


# ==========================================
# 文件读取
# ==========================================

def extract_file_text(uploaded_file):

    name = uploaded_file.name.lower()
    raw = uploaded_file.getvalue()

    if name.endswith(".pdf"):

        from pypdf import PdfReader

        reader = PdfReader(io.BytesIO(raw))

        text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )

    elif name.endswith(".docx"):

        from docx import Document

        document = Document(io.BytesIO(raw))

        text = "\n".join(
            p.text for p in document.paragraphs
        )

    elif name.endswith((".txt", ".md", ".csv")):

        text = raw.decode(
            "utf-8-sig",
            errors="replace"
        )

    else:
        raise ValueError("不支持此文件格式")

    text = text.strip()

    if not text:
        return "文件中没有提取到可读取的文本。"

    return text[:16000]


# ==========================================
# UI 样式
# ==========================================

st.markdown("""
<style>

:root {
    --yx-ink: #514866;
    --yx-muted: #9690a4;
    --yx-purple: #a58bea;
}

.stApp {
    background:
        radial-gradient(
            circle at 8% 7%,
            rgba(224,202,255,.72),
            transparent 34%
        ),
        radial-gradient(
            circle at 92% 8%,
            rgba(255,220,232,.76),
            transparent 35%
        ),
        radial-gradient(
            circle at 55% 100%,
            rgba(214,230,255,.72),
            transparent 43%
        ),
        linear-gradient(
            135deg,
            #fbf7ff,
            #fff7f7,
            #f4f7ff
        );
}

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: transparent !important;
}

[data-testid="stSidebar"] {
    background: rgba(255,255,255,.66) !important;
    backdrop-filter: blur(22px);
    border-right: 1px solid rgba(255,255,255,.9);
}

[data-testid="stSidebarContent"] {
    background: transparent !important;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1120px;
    padding-top: 1.4rem;
    padding-bottom: 6rem;
}

h1, h2, h3, h4, p, label {
    color: var(--yx-ink);
}

/* 品牌 */

.yx-brand {
    color: #51466e;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -.8px;
}

.yx-subtitle {
    color: #9993a8;
    font-size: 12px;
    margin-top: 5px;
}

.yx-section {
    color: #a19aad;
    font-size: 10px;
    font-weight: 750;
    letter-spacing: 1.6px;
    margin: 18px 0 10px;
}

/* 灵感球 */

.yx-hero {
    text-align: center;
    padding: 50px 10px 20px;
}

.yx-orb-stage {
    width: 150px;
    height: 150px;
    margin: 0 auto 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
}

.yx-orb-glow {
    position: absolute;
    width: 132px;
    height: 132px;
    border-radius: 50%;
    background: rgba(197,170,255,.30);
    filter: blur(25px);
    animation: yxGlow 4s ease-in-out infinite;
}

.yx-orb-ring {
    position: absolute;
    width: 112px;
    height: 112px;
    border: 1px solid rgba(174,148,224,.38);
    border-radius: 50%;
    animation: yxSpin 14s linear infinite;
}

.yx-orb-ring:after {
    content: "";
    position: absolute;
    width: 8px;
    height: 8px;
    left: 15px;
    top: 14px;
    border-radius: 50%;
    background: #d6baff;
    box-shadow: 0 0 12px #c5a4ff;
}

.yx-orb {
    width: 76px;
    height: 76px;
    border-radius: 50%;
    position: relative;

    background:
        radial-gradient(
            circle at 28% 22%,
            #fff,
            #f8eaff 22%,
            #dfccff 48%,
            #c8d9ff 73%,
            #f6d8eb
        );

    box-shadow:
        0 0 24px rgba(180,151,242,.42),
        0 12px 32px rgba(160,135,220,.18),
        inset 0 4px 14px white;

    animation:
        yxFloat 4s ease-in-out infinite,
        yxPulse 3.6s ease-in-out infinite;
}

.yx-orb:before {
    content: "";
    position: absolute;
    width: 24px;
    height: 13px;
    top: 13px;
    left: 14px;
    border-radius: 50%;
    background: rgba(255,255,255,.9);
    filter: blur(5px);
}

.yx-orb:after {
    content: "";
    position: absolute;
    width: 9px;
    height: 9px;
    right: -7px;
    top: 8px;
    border-radius: 50%;
    background: white;
    box-shadow: 0 0 13px #d5bdff;
}

@keyframes yxFloat {
    0%,100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-11px);
    }
}

@keyframes yxPulse {
    0%,100% {
        scale: 1;
    }
    50% {
        scale: 1.055;
    }
}

@keyframes yxSpin {
    from {
        transform: rotate(0deg);
    }
    to {
        transform: rotate(360deg);
    }
}

@keyframes yxGlow {
    0%,100% {
        opacity: .45;
        transform: scale(.88);
    }
    50% {
        opacity: .95;
        transform: scale(1.12);
    }
}

/* 欢迎文字 */

.yx-title {
    color: #514866;
    font-size: clamp(23px, 3vw, 31px);
    font-weight: 720;
    letter-spacing: -.7px;
    line-height: 1.35;
}

.yx-description {
    color: #9992a8;
    font-size: 13px;
    margin-top: 10px;
}

/* 模式选择 */

.yx-mode-caption {
    color: #a29aae;
    text-align: center;
    font-size: 10px;
    letter-spacing: 1.3px;
    margin: 8px 0 6px;
}

div[data-testid="stPills"] button {
    border-radius: 999px !important;
    border: 1px solid rgba(255,255,255,.95) !important;
    background: rgba(255,255,255,.72) !important;
    color: #665b78 !important;
    min-height: 36px !important;
    font-size: 12px !important;
    padding: 5px 14px !important;
}

div[data-testid="stPills"] button[aria-pressed="true"] {
    background: rgba(178,153,229,.22) !important;
    border-color: rgba(167,139,223,.55) !important;
    color: #5c4a80 !important;
}

/* 按钮 */

.stButton > button {
    border-radius: 13px !important;
    border: 1px solid rgba(255,255,255,.95) !important;
    background: rgba(255,255,255,.72) !important;
    color: #665b78 !important;
    transition: .2s ease;
}

.stButton > button:hover {
    border-color: #cbb8ee !important;
    background: white !important;
    color: #715a9a !important;
    transform: translateY(-1px);
}

.stButton > button p {
    color: inherit !important;
}

/* 历史搜索 */

[data-testid="stSidebar"] [data-testid="stTextInput"] input {
    background: rgba(255,255,255,.8) !important;
    border: 1px solid rgba(220,210,235,.85) !important;
    border-radius: 12px !important;
    color: var(--yx-ink) !important;
}

/* 输入框 */

[data-testid="stChatInput"] > div {
    background: rgba(255,255,255,.94) !important;
    border: 1px solid rgba(255,255,255,.98) !important;
    border-radius: 20px !important;
    box-shadow: 0 8px 28px rgba(120,100,160,.10);
}

[data-testid="stChatInput"] textarea {
    color: var(--yx-ink) !important;
    background: transparent !important;
}

/* 消息 */

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,.72) !important;
    border: 1px solid rgba(255,255,255,.95) !important;
    border-radius: 17px !important;
    padding: 14px 16px !important;
}

/* 页脚 */

.yx-footer {
    color: #aaa2b6;
    text-align: center;
    font-size: 11px;
    line-height: 1.8;
    padding: 18px 0 28px;
}

/* 手机适配 */

@media(max-width:768px) {

    .yx-hero {
        padding: 28px 4px 16px;
    }

    .yx-orb-stage {
        height: 125px;
    }

    .yx-orb {
        width: 65px;
        height: 65px;
    }

    [data-testid="stMainBlockContainer"] {
        padding-left: 1rem;
        padding-right: 1rem;
    }

}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 侧边栏
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="yx-brand">✦ Yx AI</div>'
        '<div class="yx-subtitle">'
        'Your Intelligent Assistant'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    if st.button(
        "＋  新建对话",
        use_container_width=True,
        key="new_chat"
    ):

        new_id = str(uuid.uuid4())

        st.session_state.chats[new_id] = {
            "title": "新对话",
            "messages": []
        }

        st.session_state.active_chat = new_id
        st.session_state.mode_choice = "智能聊天"

        st.rerun()

    st.divider()

    st.markdown(
        '<div class="yx-section">MY CHATS</div>',
        unsafe_allow_html=True
    )

    search_text = st.text_input(
        "搜索历史对话",
        placeholder="搜索历史对话…",
        label_visibility="collapsed",
        key="history_search"
    )

    for chat_id, chat_item in reversed(
        list(st.session_state.chats.items())
    ):

        title = chat_item.get("title", "新对话")

        if (
            search_text
            and search_text.casefold() not in title.casefold()
        ):
            continue

        name_col, delete_col = st.columns([5, 1])

        with name_col:

            if st.button(
                ("● " if chat_id == st.session_state.active_chat else "")
                + title[:25],
                key=f"open_{chat_id}",
                use_container_width=True,
                type=(
                    "primary"
                    if chat_id == st.session_state.active_chat
                    else "secondary"
                )
            ):

                st.session_state.active_chat = chat_id
                st.rerun()

        with delete_col:

            if st.button(
                "×",
                key=f"delete_{chat_id}",
                help="删除这段对话"
            ):

                del st.session_state.chats[chat_id]

                if st.session_state.active_chat == chat_id:

                    if st.session_state.chats:

                        st.session_state.active_chat = next(
                            iter(st.session_state.chats)
                        )

                    else:

                        replacement_id = str(uuid.uuid4())

                        st.session_state.chats[replacement_id] = {
                            "title": "新对话",
                            "messages": []
                        }

                        st.session_state.active_chat = replacement_id

                st.rerun()

    st.divider()

    st.markdown(
        '<div class="yx-section">ABOUT</div>',
        unsafe_allow_html=True
    )

    st.caption("✦ Yx AI · Version 9.0")
    st.caption("简约 · 优雅 · 智能")


# ==========================================
# 当前对话
# ==========================================

active_id = st.session_state.active_chat
chat = st.session_state.chats[active_id]
messages = chat["messages"]


# ==========================================
# 欢迎页面
# ==========================================

if not messages:

    st.markdown("""
    <div class="yx-hero">

        <div class="yx-orb-stage">

            <div class="yx-orb-glow"></div>

            <div class="yx-orb-ring"></div>

            <div class="yx-orb"></div>

        </div>

        <div class="yx-title">
            What would you like help with first?
        </div>

        <div class="yx-description">
            欢迎来到 Yx AI，你的专属智能助手
        </div>

    </div>
    """, unsafe_allow_html=True)

else:

    st.markdown(
        f"<div style='padding:8px 2px 16px;"
        f"color:#756987;font-size:18px;font-weight:650'>"
        f"{html.escape(str(chat['title']))}</div>",
        unsafe_allow_html=True
    )

    for message in messages:

        with st.chat_message(message["role"]):
            st.markdown(message["display"])


# ==========================================
# 唯一模式选择栏
# ==========================================

st.markdown(
    '<div class="yx-mode-caption">选择当前模式</div>',
    unsafe_allow_html=True
)

selected_mode = st.pills(
    "当前模式",
    options=list(MODES.keys()),
    selection_mode="single",
    key="mode_choice",
    label_visibility="collapsed"
)

if selected_mode not in MODES:
    selected_mode = "智能聊天"


# ==========================================
# 聊天输入 + 文件上传
# ==========================================

prompt = st.chat_input(
    "给 Yx AI 发送消息…",
    accept_file="multiple",
    file_type=SUPPORTED_TYPES
)

if prompt:

    user_text = (prompt.text or "").strip()

    uploaded_files = list(prompt.files or [])

    extracted_parts = []
    file_names = []

    for uploaded in uploaded_files:

        file_names.append(uploaded.name)

        try:

            extracted_parts.append(
                f"\n\n[附件：{uploaded.name}]\n"
                + extract_file_text(uploaded)
            )

        except Exception as exc:

            extracted_parts.append(
                f"\n\n[附件：{uploaded.name} 读取失败："
                f"{str(exc)[:300]}]"
            )

    if not user_text and not uploaded_files:
        st.stop()

    if not user_text:

        user_text = (
            "请阅读我上传的资料，提炼重点并回答其中值得注意的内容。"
        )

    display_text = user_text

    if file_names:

        display_text += (
            "\n\n📎 已上传："
            + "、".join(file_names)
        )

    api_content = user_text + "".join(extracted_parts)

    messages.append({
        "role": "user",
        "content": api_content,
        "display": display_text
    })

    if chat["title"] == "新对话":

        chat["title"] = user_text.replace("\n", " ")[:26] or "文件分析"

    with st.chat_message("user"):
        st.markdown(display_text)

    with st.chat_message("assistant"):

        if not API_KEY:
            answer = """Yx AI 的界面已启动，但还没有配置 AI 服务密钥。

请在 Streamlit 应用的 Settings → Secrets 中添加：

```toml
OPENAI_API_KEY = "你的 API Key"
OPENAI_MODEL = "gpt-4o-mini"
```

保存后重新启动应用即可。请勿把 API Key 提交到公开 GitHub 仓库。"""
        else:
            try:
                client = make_client()
                api_messages = [
                    {
                        "role": "system",
                        "content": MODES[selected_mode]
                    }
                ]

                for item in messages:
                    api_messages.append({
                        "role": item["role"],
                        "content": item["content"]
                    })

                with st.spinner("Yx AI 正在思考…"):
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=api_messages
                    )

                answer = (
                    response.choices[0].message.content or ""
                ).strip()

                if not answer:
                    answer = "这次没有收到可显示的回复，请再试一次。"

            except Exception as exc:
                answer = (
                    "这次请求没有成功。请检查 API 配置和网络连接后重试。\n\n"
                    f"错误类型：{type(exc).__name__}\n\n"
                    f"错误信息：{str(exc)[:400]}"
                )

        messages.append({
            "role": "assistant",
            "content": answer,
            "display": answer
        })

        st.markdown(answer)
