import requests
import streamlit as st

def get_llama_response(input_text):
    response = requests.post(
        "http://localhost:8000/poem/invoke",
        json={"input": {"topic": input_text}}
    )
    print("DEBUG RESPONSE:", response.json())
    return response.json()['output']

def get_gemma_response(input_text):
    response = requests.post(
        "http://localhost:8000/essay/invoke",
        json={"input": {"topic": input_text}}
    )
    print("DEBUG RESPONSE:", response.json())
    return response.json()['output']

st.title("Langchain Demo with LLAMA3 and GEMMA API")

input_text = st.text_input("Write a poem on")
input_text1 = st.text_input("Write a essay on")

if input_text:
    st.write(get_llama_response(input_text))
    st.write(get_llama_response(input_text1))
