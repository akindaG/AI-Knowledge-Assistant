# 🧠 AI Knowledge Assistant
An intelligent **AI-powered document assistant** that can read, understand, and answer questions from your **PDFs** using **Machine Learning, NLP, and Vector Embeddings**.

---

## 🚀 Features

✅ Extracts and cleans text from PDFs  
✅ Generates embeddings using **Sentence Transformers**  
✅ Stores embeddings efficiently using **FAISS vector database**  
✅ Answers user questions about PDF content with context  
✅ OCR support for scanned PDFs via **Tesseract**  
✅ Simple interactive UI built with **Streamlit**

---

---

## 🚀 Tech Stack

**Frontend:**  
- Streamlit (Interactive Web Interface)  
- HTML/CSS (via Streamlit components)

**Backend & ML:**  
- Python 3.10+  
- PyMuPDF (PDF text extraction)  
- FAISS (vector indexing for similarity search)  
- Hugging Face Transformers (LLM — Falcon-7B-Instruct)  
- SentenceTransformers (Embeddings)  

**Infrastructure:**  
- Virtual Environment (venv)  
- Docker (for deployment)  
- GitHub Actions (CI/CD ready)

---

## ✨ Features

- 📄 Upload and read multiple PDFs  
- 🧠 Ask AI questions directly about document contents  
- ⚡ Uses FAISS for fast semantic search  
- 💬 LLM-powered context-based answers  
- 📊 Token-efficient query optimization  
- 🔒 Locally secure — your documents never leave your system  
- 🧰 Modular codebase for easy extension (replace model or embedder)

---

## 🧩 Folder Structure Overview


## 🧩 Project Structure


## 🗂️ Development Progress

- **Phase 1:**  
  - Created GitHub repo with proper folder structure  
  - Set up Python virtual environment (`venv`)  
  - Added `.gitignore` and `requirements.txt`  
  - Implemented `pdf_processing.py` to extract text from PDFs  

- **Phase 2:**  
  - Built Streamlit UI (`src/app.py`) for PDF upload and query input  
  - Implemented chunking and embeddings using Sentence Transformers  
  - Integrated FAISS vector search to retrieve relevant text  

- **Phase 3 :**  
  - Add LLM-based answer generation for natural responses  
  - Maintain conversation history  
  - Improve UI/UX and multi-PDF support
