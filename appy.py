import streamlit as st
from engine import check_security

st.title("🛡️ZOMBOTS:AI SHEILDS")
user_input = st.text_input("Enter your prompt:")

if st.button("Check Safety"):
    is_safe, message = check_security(user_input)
    if is_safe:
        st.success(message)
    else:
        st.error(message)