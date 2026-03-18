# 🔍 Endee Semantic Search + RAG Pipeline

This repository demonstrates how to integrate **Endee** as the vector database in a Retrieval-Augmented Generation (RAG) pipeline. It replaces FAISS with Endee to deliver scalable, efficient semantic search and contextual answer generation.  

Built as part of an AI/ML career preparation project, this repo shows the full journey: environment setup, API build, Python integration, and Dockerization.

---

## 🌟 Project Highlights
- Endee API compiled with **CMake + Clang + Ninja**
- Python SDK integration for semantic queries
- RAG pipeline using **GPT‑2** for contextual answers
- Dockerized workflow for reproducibility
- Example scripts (`query.py`, `rag.py`) to test functionality

---

## 🚀 Quickstart
For a fast demo:

```bash
git clone https://github.com/Gratitude-jas/endee.git endee-clean
cd endee-clean
mkdir build && cd build
cmake .. -G "Ninja" -DCMAKE_C_COMPILER=clang -DCMAKE_CXX_COMPILER=clang++
ninja
..\run.sh

In another terminal

pip install endee transformers
$env:ENDEE_BASE_URL="http://localhost:8095"
python query.py
python rag.py