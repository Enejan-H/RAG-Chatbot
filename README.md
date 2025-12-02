# 🚀 RAG Chatbot with Ollama, ChromaDB, and Streamlit / FastAPI

A fully local, privacy-preserving **Retrieval-Augmented Generation (RAG)** chatbot built using:

* **Ollama** (local LLMs, e.g., Llama3, Phi3, Mistral)
* **ChromaDB** (vector database for document retrieval)
* **FastAPI** or **Streamlit** (API or UI frontend)
* **LangChain** (document loading, embeddings, retrieval pipeline)

This project allows you to chat with your own documents locally — no external API needed.

---

## ✨ Features

* 🔍 **RAG pipeline**: Retrieve context-aware answers from your PDF, text, or docs.
* 🧠 **Local LLM via Ollama** (no OpenAI API keys).
* 📚 **ChromaDB vector storage** (persistent and fast).
* 📄 **Document ingestion pipeline** (PDF/Text loader + chunking + embeddings).
* 🚀 **Streamlit UI** for a simple chat interface.
* 🌐 **FastAPI backend** for production-grade API.
* ♻️ **Fully offline & reproducible**.

---

## 🧱 Project Structure

```
project/
│
├── app/
│   ├── api.py              # FastAPI backend
│   ├── ui.py               # Streamlit frontend
│   ├── rag_pipeline.py     # RAG logic (LLM, embeddings, retrieval)
│   ├── ingest.py           # Document loading & embedding
│   └── config.py           # Settings (Ollama model, DB paths)
│
├── data/
│   ├── docs/               # Your raw PDFs/TXT files
│   └── chroma/             # ChromaDB persistent storage
│
├── requirements.txt
├── Dockerfile
├── .env.example
└── README.md
```

---

## ⚙️ Requirements

### **Local Installation**

* Python 3.10+
* Ollama installed & running
  → [https://ollama.com/download](https://ollama.com/download)
* ChromaDB
* Streamlit (optional UI)
* FastAPI + Uvicorn (optional API)

### **Python Dependencies**

```
pip install -r requirements.txt
```

---

## 💾 Step 1 — Start Ollama

Download a model (example: Phi3):

```
ollama pull phi3
```

Check that Ollama is running:

```
ollama run phi3
```

---

## 📚 Step 2 — Ingest Your Documents

Place your files in:

```
data/docs/
```

Run ingestion:

```
python app/ingest.py
```

This will:

* load documents
* split them into chunks
* embed them via Ollama embeddings
* store vectors in ChromaDB

---

## 💬 Step 3 — Run the Chatbot

### **Option A — Streamlit UI**

```
streamlit run app/ui.py
```

### **Option B — FastAPI Backend**

```
uvicorn app.api:app --reload
```

API will be available at:

```
http://localhost:8000
```

---

## 🧠 How the RAG Pipeline Works

1. **User asks a question**
2. Query is embedded using Ollama embeddings
3. ChromaDB retrieves the most relevant document chunks
4. LLM (Phi3, Llama3, etc.) receives the question + retrieved context
5. LLM generates a grounded, factual answer
6. Answer returned to UI or API

---

## 🐳 Docker Support (Optional)

Build image:

```
docker build -t ragbot .
```

Run container:

```
docker run -p 8000:8000 ragbot
```

> Make sure Ollama is running on your host machine and accessible inside Docker.

---

## 📝 Environment Variables

Copy `.env.example`:

```
cp .env.example .env
```

Configure:

```
OLLAMA_MODEL=phi3
CHROMA_PATH=./data/chroma
DOCS_PATH=./data/docs
```

---

## 🧪 Example Queries

* “Summarize the content of file1.pdf”
* “What does the contract say about termination?”
* “Extract key points from all uploaded documents.”

---

## 🤝 Contributing

Pull requests are welcome!
If you’d like to add features (agents, multi-models, UI improvements), feel free to open an issue.

---

## 📄 License

This project is licensed under the MIT License.

Just tell me!

