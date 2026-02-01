import chromadb
from read_pdf import chunks
from embed import embedding


embedding_list = embedding.tolist()
client = chromadb.PersistentClient("./vector_db")
collection = client.get_or_create_collection("pdf_docs")


ids = [f"id_{i}" for i in range(len(chunks))]

collection.add(
    ids = ids,
    embeddings=embedding_list,
    documents=chunks
)

print("✅ Stored embeddings in vector DB")

