
# import streamlit as st

# # from langchchain_OpenAI import OpenAI

# from langchain_openai import ChatOpenAI

# # from langchain_core import PromptTemplate, LLMChain

# from langchain_core.messages import (
#     SystemMessage,
#     HumanMessage,
#     AIMessage,
# )

# from dotenv import load_dotenv

# load_dotenv()

# st.set_page_config(
#     page_title="Chatbot",
#     page_icon="🤖"
# )

# st.subheader(
#     "You can ask me anything about the company and I will try to answer your questions."
# )

# chat = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0.5,
#     max_tokens=150
# )

# if "messages" not in st.session_state:
#     st.session_state.messages = []

# with st.sidebar:

#     system_message = st.text_input(
#         label="System role",
#         value="You are a helpful assistant."
#     )

#     user_prompt = st.text_input(
#         label="User prompt",
#         value="You are a helpful assistant."
#     )

#     if system_message:

#         if not any(
#             isinstance(x, SystemMessage)
#             for x in st.session_state.messages
#         ):
#             st.session_state.messages.append(
#                 SystemMessage(content=system_message)
#             )

#         if user_prompt:

#             st.session_state.messages.append(
#                 HumanMessage(content=user_prompt)
#             )

#             with st.spinner("Thinking..."):

#                 response = chat.invoke(
#                     st.session_state.messages
#                 )

#                 st.session_state.messages.append(response)

# # Display messages

# if len(st.session_state.messages) > 1:

#     if not isinstance(
#         st.session_state.messages[0],
#         SystemMessage
#     ):
#         st.session_state.messages.insert(
#             0,
#             SystemMessage(content=system_message)
#         )

#     for x in st.session_state.messages[1:]:

#         if isinstance(x, HumanMessage):

#             with st.chat_message("user"):
#                 st.write(x.content)

#         elif isinstance(x, AIMessage):

#             with st.chat_message("assistant"):
#                 st.write(x.content)






import streamlit as st

from dotenv import load_dotenv, find_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
)

# Load environment variables
load_dotenv(find_dotenv(), override=True)

# Streamlit page configuration
st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖"
)

st.title("Company Chatbot")

st.subheader(
    "You can ask me anything about the company and I will try to answer your questions."
)

# Create the LLM
chat = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.5,
    max_tokens=150
)

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    system_message = st.text_input(
        label="System role",
        value="You are a helpful assistant."
    )

# Add system message if it doesn't already exist
if not any(
    isinstance(message, SystemMessage)
    for message in st.session_state.messages
):
    st.session_state.messages.insert(
        0,
        SystemMessage(content=system_message)
    )

# Display previous messages
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.write(message.content)

# User input
user_prompt = st.chat_input("Ask me something...")

if user_prompt:

    # Add user's message
    st.session_state.messages.append(
        HumanMessage(content=user_prompt)
    )

    # Display user's message
    with st.chat_message("user"):
        st.write(user_prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = chat.invoke(
                st.session_state.messages
            )

            st.write(response.content)

    # Save assistant response
    st.session_state.messages.append(response)