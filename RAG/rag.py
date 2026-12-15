import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from llama_index.core import (
    VectorStoreIndex, SimpleDirectoryReader, Settings, StorageContext
)
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.node_parser import TokenTextSplitter
import chromadb

# Config Ollama
Settings.llm = Ollama(model="qwen2.5-coder:7b", request_timeout=120.0)
Settings.embed_model = OllamaEmbedding(
    model_name="nomic-embed-text",
    embed_batch_size=10  # ← Accélère x2-5
)
Settings.node_parser = TokenTextSplitter(chunk_size=512, chunk_overlap=50)

# ChromaDB persistant
chroma_client = chromadb.PersistentClient(path="./chroma_db")
chroma_collection = chroma_client.get_or_create_collection("mes_docs")
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
storage_context = StorageContext.from_defaults(vector_store=vector_store)

# === LOGIQUE CACHE ===
if chroma_collection.count() > 0:
    print(f"[CACHE] Index existant ({chroma_collection.count()} chunks) - chargement instantane")
    index = VectorStoreIndex.from_vector_store(vector_store, storage_context=storage_context)
else:
    print("[INDEXATION] Premiere fois - creation embeddings (quelques minutes)...")
    documents = SimpleDirectoryReader("./documents", recursive=True).load_data()
    print(f"[OK] {len(documents)} documents charges")
    index = VectorStoreIndex.from_documents(
        documents, 
        storage_context=storage_context, 
        show_progress=True
    )

# Query
query_engine = index.as_query_engine(similarity_top_k=3, streaming=True)

print("\n[CHAT] Posez vos questions (Ctrl+C pour quitter)")
while True:
    try:
        question = input("\n> ")
        if not question.strip():
            continue
        response = query_engine.query(question)
        print(f"\n[BOT] {response}")
    except KeyboardInterrupt:
        break
