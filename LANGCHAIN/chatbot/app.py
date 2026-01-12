# ChatOpenAI is an interface that interacts with OpenAI. It sends message
# to OpenAI and receives a structured response Object
from langchain_openai import ChatOpenAI

# ChatPromptTemplate - It is a tool for creating structured instructions
# for the AI (System - Instructions, Human - User Input dega)
from langchain_core.prompts import ChatPromptTemplate

# StrOuputParser - AI ke response mai se text extract krega. 
# AI's returns a complex metadata object, this extracts the 
# text from it
# from langchain_core.output_parser import StrOutputParser
from langchain_core.output_parsers import StrOutputParser

from langchain_community.llms import Ollama

import streamlit as st
import os
from dotenv import load_dotenv

os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
os.environ['LANGCHAIN_TRACING_V2'] = "true"
os.environ['LANGCHAIN_API_KEY'] = os.getenv("LANGCHAIN_API_KEY")

# Prompt Template
prompt = ChatPromptTemplate(
    [("system", "You are a helpful assistant. Please respond to the user queries"),
     ("user", "Question: {question}")

     ]
)

# Streamlit Framework
st.title("Langchain Demo with GEMMA3")
input_text = st.text_input("Search the topic you want")

# OLLAMA - GEMMA3
llm = ChatOpenAI(model="gemma3:1b")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))
