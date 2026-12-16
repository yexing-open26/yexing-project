import streamlit as st
from openai import OpenAI

# 页面配置
st.set_page_config(
    page_title="Yexing AI",
    page_icon="🤖",
    layout="centered"
)

# 页面标题
st.title("🤖 Yexing AI")
st.caption("你的专属人工智能聊天助手")

# 读取安全配置中的 API Key
api_key = st.secrets.get("OPENAI_API_KEY", "")

# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = []

# 清空聊天记录
if st.button("🗑️ 清空聊天"):
    st.session_state.messages = []
    st.rerun()

# 显示历史消息
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 用户输入
prompt = st.chat_input("请输入你想问 AI 的问题...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        if not api_key:
            answer = (
                "你好！我是 Yexing AI 🤖\n\n"
                "目前还没有配置 AI 服务。\n"
                "请先完成安全配置，才能开始真正的 AI 对话。"
            )
            st.info(answer)

        else:
            try:
                client = OpenAI(api_key=api_key)

                response = client.responses.create(
                    model="gpt-6.3-astra",
                    instructions=(
                        "你是 Yexing AI，一个友好、专业的中文智能助手。"
                        "请清晰、耐心地回答用户的问题。"
                    ),
                    input=st.session_state.messages
                )

                answer = response.output_text
                st.markdown(answer)

            except Exception as error:
                answer = "AI 服务暂时无法使用，请检查配置。"
                st.error(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
