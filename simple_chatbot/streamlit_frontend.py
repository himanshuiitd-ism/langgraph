import streamlit as st
from langgraph_backend import chatbot  
from langchain_core.messages import HumanMessage

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

# st.session_state -> is a dict which maintains state of messages when this files run again and again everytime , only looses data when page is refreshed manually

if 'message_history' not in st.session_state:
  st.session_state['message_history'] = []

# loading the conversation history
for message in st.session_state['message_history']:
  with st.chat_message(message['role']):
    st.text(message['content'])

#{'role': 'user', 'content': 'Hi'}
#{'role': 'assistant', 'content': 'Hello'}

user_input = st.chat_input('Type here')

if user_input:

  # first add the message to message_history
  st.session_state['message_history'].append({'role': 'user', 'content': user_input})
  # now print new messages
  with st.chat_message('user'):
    st.text(user_input)

  response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config = CONFIG)

  raw_content = response['messages'][-1].content
  if isinstance(raw_content, list):
    ai_message = "".join(
      block["text"] for block in raw_content if isinstance(block, dict) and block.get("type") == "text"
    )
  else:
    ai_message = raw_content
  # first add the message to message_history
  st.session_state['message_history'].append({'role': 'assistant', 'content': ai_message})
  with st.chat_message('assistant'):
    st.text(ai_message)