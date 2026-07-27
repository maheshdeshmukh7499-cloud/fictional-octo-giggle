import os 
import streamlit as st 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import strOutputParser
from langchain_Ollama import OllamaLLM
#prompt template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful assistant please respond to the question asked"),
        ("user", "Question:{question}")
            ]
)
#stream template
st.title("MAHES GPT")
input_text=st.text_input("what question you have in mind")
#ollama model

llm = OllamaLLM(model="gemma2:2b")

output_parser=strOutputParser()
chain = prompt | llm | output_parser

st.write(chain.invoke({"question":input_text}))
