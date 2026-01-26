from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.embeddings import OllamaEmbeddings
import bs4
import streamlit as st
import os
from langchain_groq import ChatGroq
# Chain Introduction -- Used instread of create_retrieval_chain
from langchain_core.runnables import RunnablePassthrough


from dotenv import load_dotenv
load_dotenv()

# Load the GROQ API KEY
groq_api_key = os.environ["GROQ_API_KEY"]

if "vector" not in st.session_state:
    st.session_state.embeddings = OllamaEmbeddings(model="llama3")
    st.session_state.loader = WebBaseLoader(web_paths=("https://lilianweng.github.io/posts/2023-06-23-agent/",),
                     bs_kwargs=dict(parse_only=bs4.SoupStrainer(
                         class_=("post-title","post-content","post-header")

                     )))
    st.session_state.docs = st.session_state.loader.load()
    st.session_state.text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    st.session_state.final_document = st.session_state.text_splitter.split_documents(st.session_state.docs[:5])
    st.session_state.vectors = FAISS.from_documents(st.session_state.final_document,embedding=st.session_state.embeddings)

    st.title("ChatGroq Demo")
llm = ChatGroq(groq_api_key=groq_api_key,
               model_name="llama-3.1-8b-instant")

prompt = ChatPromptTemplate.from_template(
    "Answer the questions based on the provided context only.Please provide the " \
    "most accurate response based on the question" \
    "<context>" \
    "{context}" \
    "<context>" \
    "Question: {input}"
)

retriever = st.session_state.vectors.as_retriever()

retrieval_chain = (
    {
        # "context": lambda x: retriever.get_relevant_documents(x["input"]),
        "context": lambda x: retriever.invoke(x["input"]),
        "input": RunnablePassthrough()
    }
    | prompt
    | llm
)
input_text = st.text_input("Input your prompt here")
import time

if input_text:
    start = time.process_time()
    response = retrieval_chain.invoke({"input": input_text})
    print(f"Response Time: {time.process_time() - start}")
    st.write(response.content)

    # Show retrieved documents in expander
    with st.expander("Document Similarity Search"):
        for i, doc in enumerate(st.session_state.docs):
            st.write(doc.page_content)
            st.write("----------------------------")



# # With a streamlit expander
# with st.expander("Document Similarity Search"):
#     # Find the relevant chunks
#     for i, doc in enumerate(response['context']):
#         st.write(doc.page_content)
#         st.write("----------------------------")