import streamlit as st
from PIL import Image

from modules.reasoning_engine import process_request
from modules.memory import *
from modules.validation import validate_response
from modules.gemini_repo import get_gemini_response

from modules.validation import validate_response
st.set_page_config(
    page_title="Multi-Modal AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Multi-Modal AI Assistant")
if "messages" not in st.session_state:

    history = load_history()
    if history:
        st.session_state.messages = history
    else:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! Upload an image or ask me a question."
            }
        ]

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])
uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png"]
)
image = None
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )
prompt = st.chat_input(
    "Ask a question..."
)
if prompt:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)
    #st.write("image type:",type(image))
    response = process_request(
        prompt,
        image
    )
    response = validate_response(
        response,
        prompt,
        image is not None
    )
    with st.chat_message("assistant"):
        st.write(response)
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )
    save_history(
        st.session_state.messages
    )

# Sidebar
with st.sidebar:

    st.header("Project Features")

    st.write("✅ Text Chat")
    st.write("✅ Image Analysis")
    st.write("✅ Chat Memory")
    st.write("✅ Response Validation")
    st.write("✅ Multi-Modal Reasoning")

    if st.button("Clear Chat History"):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat history cleared."
            }
        ]

        save_history(
            st.session_state.messages
        )

        st.rerun()