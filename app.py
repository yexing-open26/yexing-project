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
# ==========================================

st.html("""
<style>

:root {
    --purple: #a78bdf;
    --pink: #f2c9df;
    --text: #514866;
    --muted: #9992a8;
}

.stApp {
    background:
        radial-gradient(
            circle at 5% 5%,
            #eadbff 0,
            transparent 38%
        ),
        radial-gradient(
            circle at 95% 8%,
            #ffe2ec 0,
            transparent 38%
        ),
        radial-gradient(
            circle at 50% 100%,
            #e0eaff 0,
            transparent 45%
        ),
        linear-gradient(
            135deg,
            #faf5ff,
            #fff5f5,
            #f0f5ff
        );
}

[data-testid="stHeader"] {
    background: transparent !important;
}

[data-testid="stSidebar"] {
    background: rgba(255,255,255,.68) !important;
    backdrop-filter: blur(25px);
    border-right: 1px solid white;
}

[data-testid="stSidebarContent"] {
    background: transparent !important;
}

[data-testid="stMain"] {
    background: transparent !important;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1150px;
    padding-top: 30px;
}

h1,h2,h3,h4,p,label {
    color: #514866 !important;
}

/* 品牌 */

.yx-brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: -1px;
    color: #51466e;
}

.yx-subtitle {
    font-size: 12px;
    color: #9993a8;
    margin-top: 7px;
}

.yx-section {
    color: #a19aad;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin: 18px 0 12px;
}

/* 动态灵感球 */

.yx-orb-area {
    height: 145px;
    display: flex;
    align-items: center;
    justify-content: center;
    position: relative;
    margin: 0 auto;
}

.yx-orb {
    width: 76px;
    height: 76px;
    position: relative;
    border-radius: 50%;

    background:
        radial-gradient(
            circle at 28% 22%,
            #ffffff 0%,
            #f9edff 18%,
            #dfcaff 43%,
            #c6d4ff 68%,
            #f5d5e9 100%
        );

    box-shadow:
        0 0 18px rgba(184,153,255,.55),
        0 0 48px rgba(217,184,255,.45),
        inset 0 5px 15px rgba(255,255,255,.95);

    animation:
        yxFloat 4s ease-in-out infinite,
        yxPulse 3s ease-in-out infinite;
}

.yx-orb:before {
    content: "";
    position: absolute;
    width: 22px;
    height: 13px;
    top: 13px;
    left: 15px;
    border-radius: 50%;
    background: rgba(255,255,255,.85);
    filter: blur(5px);
}

.yx-orb:after {
    content: "";
    position: absolute;
    width: 10px;
    height: 10px;
    right: -10px;
    top: 7px;
    border-radius: 50%;
    background: white;
    box-shadow: 0 0 15px #d7c5ff;
}

.yx-orbit {
    position: absolute;
    width: 112px;
    height: 112px;
    border-radius: 50%;
    border: 1px solid rgba(180,153,230,.35);
    animation: yxSpin 12s linear infinite;
}

.yx-orbit:after {
    content: "";
    position: absolute;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #d9bfff;
    top: 12px;
    left: 17px;
    box-shadow: 0 0 12px #c5a9ff;
}

.yx-glow {
    position: absolute;
    width: 125px;
    height: 125px;
    border-radius: 50%;
    background: rgba(207,179,255,.18);
    filter: blur(28px);
    animation: yxGlow 4s ease-in-out infinite;
}

@keyframes yxFloat {
    0%,100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-13px);
    }
}

@keyframes yxPulse {
    0%,100% {
        scale: 1;
    }
    50% {
        scale: 1.07;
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
        scale: .85;
    }
    50% {
        opacity: 1;
        scale: 1.2;
    }
}

/* 欢迎文字 */

.yx-welcome {
    text-align: center;
    padding: 5px 0 24px;
}

.yx-title {
    font-size: 29px;
    font-weight: 650;
    color: #514866;
    letter-spacing: -.5px;
}

.yx-description {
    font-size: 13px;
    color: #9992a8;
    margin-top: 12px;
}

/* 功能胶囊 */

.yx-tools-label {
    text-align: center;
    font-size: 11px;
    color: #aaa1b5;
    margin: 10px 0 8px;
}

/* Streamlit 按钮 */

.stButton > button {
    background: rgba(255,255,255,.72) !important;
    border: 1px solid rgba(255,255,255,.95) !important;
    border-radius: 30px !important;
    color: #665a79 !important;
    font-size: 12px !important;
    min-height: 39px;
    transition: .25s;
    box-shadow: 0 3px 12px rgba(120,100,160,.05);
}

.stButton > button:hover {
    background: white !important;
    border-color: #c7b0ec !important;
    transform: translateY(-2px);
}

.stButton > button p {
    color: inherit !important;
}

/* 左侧历史对话 */

[data-testid="stSidebar"] [data-testid="stTextInput"] input {
    background: rgba(255,255,255,.78) !important;
    border: 1px solid rgba(210,198,230,.75) !important;
    border-radius: 13px !important;
    color: #514866 !important;
    min-height: 42px;
}

[data-testid="stSidebar"] .stButton > button {
    justify-content: flex-start !important;
    text-align: left !important;
    background: rgba(255,255,255,.52) !important;
    border: 1px solid rgba(255,255,255,.82) !important;
    border-radius: 13px !important;
    min-height: 42px;
    padding: 7px 13px !important;
    box-shadow: 0 3px 12px rgba(120,100,160,.04);
}

[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: rgba(167,139,223,.18) !important;
    border: 1px solid rgba(167,139,223,.48) !important;
    color: #5d4b83 !important;
    font-weight: 650 !important;
}

/* 输入框上方模式选择 */

.yx-mode-label {
    color: #8e83a2;
    font-size: 11px;
    margin: 0 0 4px 4px;
}

[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,.92) !important;
    border: 1px solid rgba(255,255,255,.98) !important;
    border-radius: 18px !important;
    color: #514866 !important;
    box-shadow: 0 5px 18px rgba(120,100,160,.07);
}

[data-testid="stChatInput"] > div {
    background: rgba(255,255,255,.92) !important;
    border: 1px solid white !important;
    border-radius: 20px !important;
    box-shadow: 0 8px 30px rgba(120,100,160,.10);
}

[data-testid="stChatInput"] textarea {
    color: #514866 !important;
    background: transparent !important;
}

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,.72) !important;
    border: 1px solid white !important;
    border-radius: 17px !important;
    padding: 16px !important;
}

/* 页脚 */

.yx-footer {
    text-align: center;
    color: #aaa2b6;
    font-size: 11px;
    padding: 24px;
}

/* 手机适配 */

@media(max-width:768px) {

    .yx-orb-area {
        height: 120px;
    }

    .yx-orb {
        width: 65px;
        height: 65px;
    }

    .yx-title {
        font-size: 22px;
    }

    .yx-tools-mobile {
        gap: 5px;
    }

}

</style>
""")

# ==========================================
# 侧边栏
# ==========================================

with st.sidebar:

    st.html("""
    <div class="yx-brand">✦ Yx AI</div>
    <div class="yx-subtitle">
        Your Intelligent Assistant
    </div>
    """)

    st.write("")

    if st.button(
        "＋ 新建对话",
        use_container_width=True
    ):

        cid = str(uuid.uuid4())

        st.session_state.chats[cid] = {
            "title": "新对话",
            "messages": []
        }

        st.session_state.active_chat = cid
        st.session_state.selected_mode = "智能聊天"
        st.session_state.mode_selector = "智能聊天"

        st.rerun()

    st.divider()

    st.html('<div class="yx-section">WORKSPACE</div>')

    st.caption("智能工作空间")

    st.divider()

    st.html('<div class="yx-section">MY CHATS</div>')

    search = st.text_input(
        "搜索历史",
        placeholder="搜索历史对话...",
        label_visibility="collapsed"
    )

    for cid, item in reversed(
        list(st.session_state.chats.items())
    ):

        if search.lower() not in item["title"].lower():
            continue

        if st.button(
            "◉  " + item["title"][:22],
            key="chat_" + cid,
            use_container_width=True,
            type="primary" if cid == st.session_state.active_chat else "secondary"
        ):

            st.session_state.active_chat = cid
            st.rerun()

    st.divider()

    st.html("""
    <div class="yx-section">SETTINGS</div>
    """)

    st.caption("✦ Yx AI · Version 8.0")
    st.caption("Simple · Elegant · Intelligent")

# ==========================================
# 当前聊天
# ==========================================

active_id = st.session_state.active_chat
chat = st.session_state.chats[active_id]
messages = chat["messages"]

# ==========================================
# 欢迎页面
# ==========================================

if not messages:

    st.html("""
    <div class="yx-orb-area">

        <div class="yx-glow"></div>

        <div class="yx-orbit"></div>

        <div class="yx-orb"></div>

    </div>

    <div class="yx-welcome">

        <div class="yx-title">
            What would you like help with first?
        </div>

        <div class="yx-description">
            欢迎来到 Yx AI，你的专属智能助手
        </div>

    </div>
    """)

    st.html("""
    <div class="yx-tools-label">
        EXPLORE YOUR IDEAS
    </div>
    """)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        if st.button("✦ 创意探索", use_container_width=True):
            st.session_state.selected_mode = "创意探索"
            st.session_state.mode_selector = "创意探索"
            st.rerun()

    with c2:
        if st.button("🎨 图片创作", use_container_width=True):
            st.session_state.selected_mode = "图片创作"
            st.session_state.mode_selector = "图片创作"
            st.rerun()

    with c3:
        if st.button("⌕ 深度研究", use_container_width=True):
            st.session_state.selected_mode = "深度研究"
            st.session_state.mode_selector = "深度研究"
            st.rerun()

    with c4:
        if st.button("✎ 学习助手", use_container_width=True):
            st.session_state.selected_mode = "学习助手"
            st.session_state.mode_selector = "学习助手"
            st.rerun()

else:

    for message in messages:

        with st.chat_message(message["role"]):
            st.markdown(message["display"])

# ==========================================
# 输入框模式选择
# ==========================================

mode_options = [
    "智能聊天",
    "创意探索",
    "图片创作",
    "深度研究",
    "学习助手"
]

if "mode_selector" not in st.session_state:
    st.session_state.mode_selector = st.session_state.selected_mode

mode_col, spacer_col = st.columns([1.15, 4.85])

with mode_col:
    st.selectbox(
        "选择模式",
        mode_options,
        key="mode_selector",
        label_visibility="collapsed"
    )

st.session_state.selected_mode = st.session_state.mode_selector

# ==========================================
# 聊天输入 + 文件上传
# ==========================================

prompt = st.chat_input(
    "Ask anything...",
    accept_file="multiple",
    file_type=[
        "pdf",
        "txt",
        "md",
        "csv",
        "docx"
    ]
)

if prompt:

    user_text = prompt.text or ""

    attachments = []
    file_context = []

    for file in prompt.files:

        attachments.append(file.name)

        try:

            content = read_file(file)

            file_context.append(
                f"\n\n文件名称：{file.name}\n"
                f"文件内容：\n{content[:12000]}"
            )

        except Exception as e:

            file_context.append(
                f"\n文件 {file.name} 读取失败：{e}"
            )

    if not user_text.strip() and not attachments:

        st.stop()

    if not user_text.strip():
        user_text = "请阅读我上传的文件并总结重点。"

    display_text = user_text

    if attachments:

        display_text += (
            "\n\n📎 附件："
            + "、".join(attachments)
        )

    full_text = user_text + "".join(file_context)

    messages.append({
        "role": "user",
        "content": full_text,
        "display": display_text
    })

    if chat["title"] == "新对话":

        chat["title"] = user_text[:24]

    with st.chat_message("user"):

        st.markdown(display_text)

    with st.chat_message("assistant"):

        if not client:

            answer = (
                "✦ Yx AI\n\n"
                "界面已经准备好了！\n\n"
                "但还没有配置 AI API Key。\n"
                "请先在 Streamlit 的 App Settings → Secrets "
                "中配置 OPENAI_API_KEY，才能启用真实 AI 对话。"
            )

            st.markdown(answer)

        else:

            mode_instructions = {
                "智能聊天": "请作为友好的智能助手回答问题。",
                "创意探索": "请帮助用户探索创意，提供清晰且有启发性的思路。",
                "图片创作": "请帮助用户设计图片创意、构图和生成提示词。不要声称已经生成图片。",
                "深度研究": "请深入分析问题，区分事实、推断和不确定信息。",
                "学习助手": "请作为耐心的学习助手，分步骤解释知识。"
            }

            api_messages = [
                {
                    "role": "system",
                    "content": (
                        "你是 Yx AI，一个可靠、友好、清晰的 AI 助手。"
                        + mode_instructions.get(
                            st.session_state.selected_mode,
                            ""
                        )
                        + "请使用用户当前使用的语言回答。"
                    )
                }
            ]

            for msg in messages[-12:]:

                api_messages.append({
                    "role": msg["role"],
                    "content": msg["content"][:15000]
                })

            try:

                client_stream = client.chat.completions.create(
                    model=MODEL,
                    messages=api_messages,
                    stream=True
                )

                result = []

                def generate():

                    for chunk in client_stream:

                        if not chunk.choices:
                            continue

                        delta = chunk.choices[0].delta.content

                        if delta:
                            result.append(delta)
                            yield delta

                st.write_stream(generate())

                answer = "".join(result)

                if not answer:
                    answer = "暂时没有收到有效回复，请再试一次。"

            except Exception as e:

                answer = (
                    "抱歉，AI 服务暂时无法连接。\n\n"
                    "请检查 API Key、模型名称和 API 账户状态。\n\n"
                    f"错误信息：{str(e)[:500]}"
                )

                st.error(answer)

        messages.append({
            "role": "assistant",
            "content": answer,
            "display": answer
        })

    st.rerun()

# ==========================================
# 页脚
# ==========================================

st.html("""
<div class="yx-footer">

    ✦ Yx AI · Version 8.0

    <br><br>

    A Simple and Elegant AI Experience

</div>
""")
