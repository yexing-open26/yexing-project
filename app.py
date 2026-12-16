import streamlit as st
import uuid

st.set_page_config(
    page_title="Yx AI",
    page_icon="🤖",
    layout="wide"
)

# 页面样式
st.markdown("""
<style>
.stApp {
    background: #101116;
    color: white;
}

[data-testid="stSidebar"] {
    background: #191a23;
}

h1, h2, h3, p {
    color: white;
}

.stChatMessage {
    background: #20212b;
    border-radius: 15px;
    padding: 15px;
}

button {
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)


# 初始化聊天数据
if "conversations" not in st.session_state:
    first_id = str(uuid.uuid4())

    st.session_state.conversations = {
        first_id: []
    }

    st.session_state.active_chat = first_id


if "chat_counter" not in st.session_state:
    st.session_state.chat_counter = 1


# 新建聊天
def new_chat():
    chat_id = str(uuid.uuid4())

    st.session_state.conversations[chat_id] = []
    st.session_state.active_chat = chat_id


# 左侧菜单
with st.sidebar:

    st.markdown("# 🤖 Yx AI")
    st.caption("Your AI Assistant")

    st.divider()

    st.button(
        "＋ 新建对话",
        use_container_width=True,
        on_click=new_chat
    )

    st.markdown("### 📚 历史对话")

    for chat_id, messages in reversed(
        list(st.session_state.conversations.items())
    ):

        if messages:
            title = messages[0]["content"][:18]
        else:
            title = "新对话"

        if chat_id == st.session_state.active_chat:
            title = "● " + title

        if st.button(
            title,
            key=chat_id,
            use_container_width=True
        ):
            st.session_state.active_chat = chat_id
            st.rerun()

    st.divider()

    st.caption("Yx AI · Version 2.0")


# 当前聊天
active_id = st.session_state.active_chat
messages = st.session_state.conversations[active_id]


# 主界面
st.markdown(
    "<h1 style='text-align:center;'>🤖 Yx AI</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>你的专属 AI 智能助手</p>",
    unsafe_allow_html=True
)

st.write("")


# 清空当前聊天
if st.button("🗑️ 清空当前对话"):
    st.session_state.conversations[active_id] = []
    st.rerun()


# 显示聊天记录
if not messages:

    st.markdown(
        "<h3 style='text-align:center;'>今天有什么可以帮你？</h3>",
        unsafe_allow_html=True
    )

else:

    for message in messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


# 输入消息
prompt = st.chat_input("发送消息给 Yx AI...")


if prompt:

    messages.append({
        "role": "user",
        "content": prompt
    })

    answer = (
        "你好！我是 Yx AI 🤖\n\n"
        "我已经记录了你当前对话中的消息。\n\n"
        "目前仍处于演示模式，尚未连接真正的 AI 模型。"
    )

    messages.append({
        "role": "assistant",
        "content": answer
    })

    st.rerun()
