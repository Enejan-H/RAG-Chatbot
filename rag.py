from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma


# 1. Load docs
file_path = "data/docs/file1.pdf"

loader = PyPDFLoader(file_path)
docs = loader.load()

# 2. Split
text_splitter = RecursiveCharacterTextSplitter(chunk_size = 500, chunk_overlap = 0)
texts = text_splitter.split_documents(docs)


# 3. Embeddings
emb = OllamaEmbeddings(model="nomic-embed-text")

# 4. Vector store
# db = FAISS.from_documents(texts, emb)
# retriever = db.as_retriever()


# 1. Create vector store
db = Chroma.from_documents(
    documents=texts,
    embedding=emb,
    persist_directory="./chroma_db"  # directory to store DB
)

# 2. Create retriever
retriever = db.as_retriever()


# 5. LLM
llm = OllamaLLM(model="phi3")

# 6. Query function
def query_rag_bot(question: str):
    docs_retrieved = retriever.invoke(question)
    response = llm.invoke(f"Context: {docs_retrieved}\n\nQuestion: {question}")
    return response
