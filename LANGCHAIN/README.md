# 🔗 LangChain Ecosystem — Overview

A modular deep-dive into the modern Generative AI stack. This repository demonstrates multiple production-ready Retrieval-Augmented Generation (RAG) pipelines and integrations — from low-latency inference (Groq) and open-source models (Hugging Face) to edge-friendly vector stores and agent-driven workflows.

---

## Table of contents
- [Architecture overview](#architecture-overview)
- [Common RAG pipeline](#common-rag-pipeline)
- [Folder guide](#folder-guide)
  - [Groq](#groq)
  - [Hugging Face](#hugging-face)
  - [Agents](#agents)
  - [ObjectBox](#objectbox)
  - [RAG & Chain](#rag--chain)
- [Quick setup](#quick-setup)
  - [Environment variables (.env)](#environment-variables-env)
  - [Install core packages](#install-core-packages)
- [Usage notes](#usage-notes)
- [Contributing](#contributing)
- [License](#license)

---

## Architecture overview

Most implementations in this repo follow a standardized RAG (Retrieval-Augmented Generation) pipeline. This provides a consistent, modular approach for ingesting documents, embedding them, and building retrieval-enabled LLM flows.

### Common RAG pipeline
1. Ingest — PDF/Web Loaders (e.g., PyPDF, WebBaseLoader)  
2. Chunk — RecursiveCharacterTextSplitter  
3. Embed — OllamaEmbeddings or HuggingFaceBGEEmbeddings  
4. Store — Vector DB (varies by folder)  
5. Retrieve — LangChain chains (e.g., create_retrieval_chain)  
6. Respond — LLM or agent produces final output using retrieved context

---

## Folder guide

Each top-level folder demonstrates a different stack or approach. Use the folder README files for folder-specific instructions and requirements.

### 1. ⚡ Groq (/groq)
- Focus: Groq inference engine for near-instant responses and production throughput.  
- VectorDB: Cassandra (AstraDB) via the cassio library.  
- Components: WebBaseLoader for scraping, RecursiveCharacterTextSplitter for chunking.  
- Best for: Real-time, production-grade RAG workflows.

### 2. 🤗 Hugging Face (/huggingface)
- Focus: Open-source models and local inference.  
- LLM examples: Mistral-7B, Zephyr, Google Gemma (via Hugging Face Endpoint).  
- VectorDB: FAISS (local).  
- Best for: Privacy-focused projects and local deployments without high API costs.

### 3. 🤖 Agents (/agents)
- Focus: Agent-style workflows where LLMs call external tools.  
- Tools: Search integrations (Tavily), WikipediaAPIWrapper, ArXiv, etc.  
- Logic: create_react_agent or OpenAIFunctionsAgent patterns.  
- Best for: Autonomous assistants that can browse, query, and act.

### 4. 📦 ObjectBox (/objectbox)
- Focus: Edge-optimized vector storage for mobile or offline use.  
- VectorDB: ObjectBox — lightweight and fast compared to typical server-side DBs.  
- Best for: Offline-first apps and high-performance local search.

### 5. 🏗️ RAG & Chain (/rag, /chain)
- RAG: Examples for handling PDFDirectoryLoaders, PyPDF, and connecting your own documents.  
- Chain: Demonstrations of LLMChain workflows and the newer LCEL (LangChain Expression Language).

---

## Quick setup

Follow these steps to get a working environment. Some folders may require additional or different dependencies — check each folder's README.

### Environment variables (.env)
Create a `.env` file in the project root (or in the specific folder) and populate only the keys needed for the workflows you intend to run.

```bash
# Core keys
OPENAI_API_KEY="sk-..."
GROQ_API_KEY="gsk_..."
HF_TOKEN="hf_..."

# Database / Vector DB (example for AstraDB)
ASTRA_DB_APPLICATION_TOKEN="AstraCS:..."
ASTRA_DB_ID="your-uuid-here"
```

Keep secrets secure and do not commit `.env` to source control.

### Install core packages

A minimal set of packages used across folders:

```bash
pip install langchain langchain-community langchain-openai langchain-groq cassio faiss-cpu objectbox
```

Note: Individual folders may include their own `requirements.txt` or extra dependencies (e.g., huggingface-hub, Ollama client, Groq SDK). Install per-folder requirements where applicable.

---

## Usage notes

- Check each folder for example scripts and folder-specific instructions.  
- Many examples expect a populated `.env` file with the relevant API keys and database tokens.  
- For local FAISS experiments, ensure system memory and CPU resources are sufficient for embedding and indexing large corpora.  
- When deploying to production (Groq, Astra, ObjectBox), consult the provider docs for best practices on connection strings, credentials, and scaling.

---

## Contributing

Contributions, issues, and suggestions are welcome. If you add examples, please:
- Keep code examples minimal and well-documented.
- Add or update a folder-level README if you introduce new workflows.
- Avoid committing secrets or large model artifacts.

---

## License

This repository follows the license specified at the project root. Check the LICENSE file for details.

---

If you'd like, I can:
- Open a pull request with this updated README,
- or produce a diff/patch you can apply locally.
Which would you prefer?