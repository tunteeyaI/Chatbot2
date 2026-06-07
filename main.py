import streamlit as st
from hf import generate_response
#configure the page
st.set_page_config(page_title="Chatty")
st.title("Your AI Assistant,Chatty")
#chat jistory
if "messages" not in st.session_state:
    st.session_state.messages=[]
#display the messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
#user input
user_input=st.chat_input("What's on your mind today?")
if user_input:
    #store the message
    st.session_state.messages.append({"role":"user","content":user_input})
    with st.chat_message("user"):
        st.write(user_input)
        #generate a response
    with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response=generate_response(user_input)
                st.write(response)
    #store the conversation
    st.session_state.messages.append({"role":"assistant","content":response})