import streamlit as st

st.set_page_config(
    page_title="Yx AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #101116;
    color: white;
}

[data-testid="stSidebar"] {
    background: #191a23;
}

h1, h2, h3, p, label {
    color: white !important;
}

.stChatMessage {
    background: #20212b;
    border-radius: 15px;
    padding: 15px;
}

.stChatInput {
    border-radius: 15px;
}

button {
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.markdown("# 🤖 Yx AI")
    st.caption("Your AI Assistant")

    st.divider()

    if st.button("＋ 新建对话", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("### 历史对话")

    st.caption("当前版本暂不保存历史会话")

    st.divider()

    st.caption("Yx AI · Version 1.0")

st.markdown(
    "<h1 style='text-align:center;'>🤖 Yx AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#999;'>你的专属 AI 智能助手</p>",
    unsafe_allow_html=True
)

st.write("")

if not st.session_state.messages:
    st.markdown(
        "<h3 style='text-align:center;'>今天有什么可以帮你？</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#999;'>"
        "向 Yx AI 提问，开启智能对话"
        "</p>",
        unsafe_allow_html=True
    )

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("发送消息给 Yx AI...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    answer = (
        "你好！我是 Yx AI 🤖\n\n"
        "目前处于界面演示阶段，尚未连接真正的 AI 模型。\n\n"
        "后续我们将为我接入 AI 对话能力！"
    )

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
