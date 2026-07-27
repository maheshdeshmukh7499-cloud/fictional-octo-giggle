import streamlit as st 
import panda as pd
import numpy as np

st.title("my first app")
st.write("hello ishant")
st.text("Lets start with ")

name = st.text_input("Enter name: ")
if st.button("Greet"):
   st.success(f"Hello, {name}!")
   
