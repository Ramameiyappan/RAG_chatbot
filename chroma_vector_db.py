import chromadb
from chromadb.utils import embedding_functions

client = chromadb.PersistentClient(path="./chroma_db")

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="all-MiniLM-L6-v2"
)

collection = client.get_or_create_collection(
    name="nlp_docs",
    embedding_function=embedding_function
)

def add_data(chunks, ids, file_name):
    metadatas = [{"source": file_name} for _ in chunks]

    collection.add(documents=chunks, metadatas=metadatas, ids=ids)

def retrieve(query, k=3):
    results = collection.query(
        query_texts=[query],
        n_results=k
    )
    
    if not results["documents"]:
        return []
    
    return results["documents"][0]