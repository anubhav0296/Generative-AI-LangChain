from fastapi import FastAPI
# from langchain.prompts import ChatPromptTemplate
# from langchain.chat_models import ChatOpenAI
from langchain_openai import ChatOpenAI
# from langchain.schema.runnable import RunnableSequence
from langchain_core.runnables import RunnableSequence
from langserve import add_routes # Import add_routes
from langchain_core.prompts import ChatPromptTemplate

import uvicorn
import os
from langchain_community.llms import Ollama
# from langchain_community.llms import OllamaLLM
from langchain_ollama import OllamaLLM
from dotenv import load_dotenv

load_dotenv()

# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

app = FastAPI(
        title= "Lanchain Serve",
        version= "1.0",
        decsription= "A Simple API Server"

)

# add_routes(
#     app,
#     ChatOpenAI(),
#     path= "/openai"
# )

# model = ChatOpenAI()

model = Ollama(model="gemma3:1b")

# Ollama
llm = OllamaLLM(model="llama3")

prompt1 = ChatPromptTemplate.from_template(
    "Write me an essay about {topic} with 100 words"
)

prompt2 = ChatPromptTemplate.from_template(
    "Write me an poem about {topic} with 100 words"
)

add_routes(
    app,
    prompt1|model,
    path= "/essay"
)

add_routes(
    app,
    prompt2|llm,
    path= "/poem"
)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)

