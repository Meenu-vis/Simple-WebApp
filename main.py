import streamlit as st

st.title("Hello, Streamlit! 🚀")
st.write("This is a simple web app built using Streamlit.")

# Adding user input
name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello, {name}!")
