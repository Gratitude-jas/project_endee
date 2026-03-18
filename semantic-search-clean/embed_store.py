import os, pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-mpnet-base-v2")
texts, embeddings = [], []

for file in os.listdir("data"):
    if file.endswith(".txt"):
        with open(os.path.join("data", file), "r", encoding="utf-8") as f:
            text = f.read().strip()
            if not text:
                continue
            texts.append(text)
            emb = model.encode(text).astype("float32")
            embeddings.append(emb)

embeddings = np.vstack(embeddings).astype("float32")
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

faiss.write_index(index, "my_index.faiss")
with open("texts.pkl", "wb") as f:
    pickle.dump(texts, f)

print("✅ Documents stored in FAISS index!")