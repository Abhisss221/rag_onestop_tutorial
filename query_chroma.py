from sentence_transformers import SentenceTransformer
import chromadb

client = chromadb.PersistentClient(path="./vector_db")

collection = client.get_collection("pdf_docs")

model = SentenceTransformer("all-MiniLM-L6-v2")

query = "who is abhishek"

query_embedding = model.encode([query]).tolist()

result = collection.query(
    query_embeddings=query_embedding,
    n_results= 3
)

print("\nTop matching chunks:\n")

for i, doc in enumerate(result["documents"][0]):
    print(f"Result {i+1}:")
    print(doc)
    print("-" * 40)