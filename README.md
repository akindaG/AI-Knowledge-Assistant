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

## 🏗️ Tech Stack

| Layer | Tools / Libraries |
|-------|--------------------|
| **Programming Language** | Python 3.10+ |
| **ML / NLP Models** | Hugging Face Transformers, Sentence Transformers |
| **Vector Search** | FAISS |
| **Document Parsing** | PyMuPDF, pdfplumber |
| **OCR** | Tesseract, OpenCV |
| **UI** | Streamlit |
| **Environment** | Virtualenv / venv |

---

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
