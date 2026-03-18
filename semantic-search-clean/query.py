import faiss, pickle, numpy as np
from sentence_transformers import SentenceTransformer

index = faiss.read_index("my_index.faiss")
with open("texts.pkl", "rb") as f:
    texts = pickle.load(f)

model = SentenceTransformer("all-mpnet-base-v2")

query = input("Enter your search query: ").strip()
qvec = model.encode([query]).astype("float32")

D, I = index.search(qvec, 3)

print("\nTop relevant results:")
for j, i in enumerate(I[0]):
    # Convert distance to similarity score
    score = 1 / (1 + D[0][j])
    print(f"Score: {score:.4f} | Text: {texts[i]}")