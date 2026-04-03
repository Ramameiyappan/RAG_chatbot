# RAG Chatbot with Memory (Chroma + Gemini)

A modular Retrieval-Augmented Generation (RAG) chatbot built using Chroma vector database, Sentence Transformers for embeddings, and Google Gemini LLM.

This project combines semantic search with conversational memory to provide context-aware responses from PDF documents.

---

## 🚀 Features

* 📄 Chat with PDF documents
* 🔍 Semantic search using ChromaDB
* 🧠 Embeddings using Sentence Transformers
* 🤖 Response generation using Google Gemini
* 💬 Conversation memory (context-aware chat)
* 📂 File tracking to avoid duplicate embeddings
* 🧩 Modular and clean architecture

---

## 🛠️ Tech Stack

* Python
* ChromaDB (Vector Database)
* Sentence Transformers (Embeddings)
* Google Gemini API (LLM)
* PyPDF2 (PDF processing)

---

## 📁 Project Structure

```
project/
│
├── main.py
├── memory.py
├── chroma_vector_db.py
├── making_chunk.py
├── pdf_text_extraction.py
├── file_tracker.py
│
├── file/                 # Place your PDF files here
│
├── .gitignore
├── requirements.txt
├── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone https://github.com/Ramameiyappan/RAG_chatbot
cd rag_chatbot
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Create `.env` file

Create a `.env` file in the root directory and add:

```
GEMINI_API_KEY=your_api_key_here
```

---

### 4. Run the project

```
python main.py
```

---

## 🧪 Usage

1. Place your PDF file inside the `file/` folder
2. Run the script
3. Enter the file name (without `.pdf`)
4. Start asking questions

---

## 🧠 How It Works

1. PDF is loaded and converted into text
2. Text is split into chunks
3. Chunks are converted into embeddings
4. Stored in Chroma vector database
5. User query is embedded and matched with similar chunks
6. Retrieved context + conversation memory → sent to LLM
7. LLM generates context-aware response
