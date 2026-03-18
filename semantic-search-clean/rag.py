import faiss, pickle, numpy as np
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForCausalLM, AutoTokenizer

class RAGPipeline:
    def __init__(self, index_file="my_index.faiss", texts_file="texts.pkl"):
        self.embed_model = SentenceTransformer("all-mpnet-base-v2")
        # ✅ Use a causal LM instead of QA pipeline
        self.tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
        self.model = AutoModelForCausalLM.from_pretrained("distilgpt2")
        self.index = faiss.read_index(index_file)
        with open(texts_file, "rb") as f:
            self.texts = pickle.load(f)

    def ask(self, question: str, top_k: int = 1):
        qvec = self.embed_model.encode([question]).astype("float32")
        D, I = self.index.search(qvec, top_k)
        if len(I[0]) == 0:
            return {"answer": "No relevant documents found.", "sources": []}

        context = self.texts[I[0][0]]
        prompt = f"Context: {context}\nQuestion: {question}\nAnswer:"

        inputs = self.tokenizer(prompt, return_tensors="pt")
        outputs = self.model.generate(**inputs, max_length=100, do_sample=True)
        answer = self.tokenizer.decode(outputs[0], skip_special_tokens=True)

        return {
            "answer": answer.replace(prompt, "").strip(),
            "sources": [{"text": context, "score": float(D[0][0])}]
        }

if __name__ == "__main__":
    rag = RAGPipeline()
    question = input("Ask a question: ")
    print(rag.ask(question))