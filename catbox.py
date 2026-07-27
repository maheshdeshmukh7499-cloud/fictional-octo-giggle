import streamlit as st 
st.title("my first streamlit app") 
st.write("hello mahes") 
st.text("lets start") 

name = st.text_input("enter name: ")
if st.button("greet"):
    st.success(f"hello, {name}!")