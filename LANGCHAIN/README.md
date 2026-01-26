🔗 LangChain Ecosystem Mastery
This repository is a modular deep-dive into the modern Generative AI stack. Whether you are looking for high-speed inference via Groq, open-source flexibility via HuggingFace, or edge-computing via ObjectBox, you will find a dedicated implementation here.

🗺️ Visual Architecture Flow
Most implementations in this repo follow this standardized RAG (Retrieval-Augmented Generation) pipeline:

1. Ingest: PDF/Web Loaders (PyPDF, WebBaseLoader).

2. Chunk: RecursiveCharacterTextSplitter.

3. Embed: OllamaEmbeddings or HuggingFaceBGEEmbeddings.

4. Store: Vector DB (Varies by folder).

5. Retrieve: LangChain Chains (create_retrieval_chain).


🗺️ Project Navigation MatrixUse this table to find the specific tech stack you want to implement.
FolderTech StackLLMVector DBKey Feature
⚡ groqGroq InferenceLlama3 / MixtralAstraDBHigh-speed Cloud RAG
🤗 huggingfaceHF HubMistral / GemmaFAISS100% Open Source
🤖 agentsLangChain AgentsOpenAI / GroqToolsSearch, Arxiv, Wiki
🚀 openaiOpenAI APIGPT-4o / GPT-3.5ChromaDBIndustry Standard RAG
📦 objectboxObjectBoxLlama3ObjectBoxOn-device Edge DB
🏗️ ragAdvanced RAGMultipleFAISS/ChromaMulti-Doc Splitting
🌐 apiLangServeVariousN/AFastAPI Endpoints
💬 chatbotConversational UIVariousMemoryStreamlit Interface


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
