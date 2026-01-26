🔗 LangChain Ecosystem Mastery -
This repository is a modular deep-dive into the modern Generative AI stack. Whether you are looking for high-speed inference via Groq, open-source flexibility via HuggingFace, or edge-computing via ObjectBox, you will find a dedicated implementation here.

🗺️ Visual Architecture Flow
Most implementations in this repo follow this standardized RAG (Retrieval-Augmented Generation) pipeline:

1. Ingest: PDF/Web Loaders (PyPDF, WebBaseLoader).

2. Chunk: RecursiveCharacterTextSplitter.

3. Embed: OllamaEmbeddings or HuggingFaceBGEEmbeddings.

4. Store: Vector DB (Varies by folder).

5. Retrieve: LangChain Chains (create_retrieval_chain).


🛠 Detailed Folder Analysis
1. ⚡ Groq (/groq)
Focuses on the Groq Inference Engine for near-instant responses.

VectorDB: Uses Cassandra (AstraDB) via the cassio library.

Components: WebBaseLoader for scraping, RecursiveCharacterTextSplitter for chunking.

Best For: Real-time production-level RAG applications.

2. 🤗 Hugging Face (/huggingface)
A deep dive into the Open Source ecosystem.

LLM: Mistral-7B, Zephyr, or Google Gemma via the HuggingFaceEndpoint.

VectorDB: FAISS (local storage).

Best For: Privacy-focused projects or local deployment without high API costs.

3. 🤖 Agents (/agents)
Explores "Thinking" LLMs that can use external tools.

Tools: Integration with Tavily (search), WikipediaAPIWrapper, and Arxiv.

Logic: Uses the create_react_agent or OpenAIFunctionsAgent.

Best For: Building autonomous assistants that can browse the internet.

4. 📦 ObjectBox (/objectbox)
Introduces a unique vector database optimized for Edge and Mobile.

VectorDB: ObjectBox, which is significantly faster and lighter than traditional server-side databases.

Best For: Applications requiring offline or high-performance local vector search.

5. 🏗️ RAG & Chain (/rag, /chain)
These folders serve as the architectural foundation.

RAG: Shows how to handle PDFDirectoryLoaders and PyPDF to talk to your own documents.

Chain: Demonstrates the evolution from LLMChain to the newer LCEL (LangChain Expression Language).


🚀 Quick Setup Guide

1. Environment Configuration
Create a .env file and populate the keys relevant to the folder you are exploring:

Bash
<!-- Core keys -->
OPENAI_API_KEY="sk-..."
GROQ_API_KEY="gsk_..."
HF_TOKEN="hf_..."

<!-- Database Keys -->
ASTRA_DB_APPLICATION_TOKEN="AstraCS:..."\n
ASTRA_DB_ID="your-uuid-here"

2. Selective Installation
Each folder contains its own requirements, but you can install the core stack here:

Bash
pip install langchain langchain-community langchain-openai langchain-groq cassio faiss-cpu objectbox
