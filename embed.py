from read_pdf import chunks

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
embedding = model.encode(chunks)

# print(len(embedding))
# print(embedding)
print(len(embedding[0]))