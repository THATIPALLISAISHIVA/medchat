# 🩺 MedChat - AI-Powered Medical Assistant

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.1-FF4B4B)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green)
![Groq](https://img.shields.io/badge/Groq-Llama3-orange)

MedChat is a Retrieval-Augmented Generation (RAG) powered chatbot designed to provide accurate medical information from a curated knowledge base. Built with **Streamlit**, **LangChain**, and **Groq's Llama 3**, it assists users with inquiries about medicines, dosages, side effects, and precautions.

---

## 🚀 Features

- **📚 RAG Architecture**: Retrieval-Augmented Generation ensures answers are grounded in your provided medical documents (PDFs/Text).
- **⚡ Fast Inference**: Powered by Groq's LPU inference engine using Llama 3.3 70B.
- **🧠 Context Aware**: Remembers conversation history for natural follow-up questions.
- **🔍 Vector Search**: Uses FAISS and HuggingFace Embeddings for efficient semantic search.
- **🛡️ Medical Disclaimer**: Includes built-in safety warnings and disclaimers.

---

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/)
- **LLM**: [Groq](https://groq.com/) (Llama-3.3-70b-versatile)
- **Embeddings**: [HuggingFace](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) (all-MiniLM-L6-v2)
- **Vector Store**: [FAISS](https://github.com/facebookresearch/faiss)
- **Framework**: [LangChain](https://www.langchain.com/)

---

## 📋 Prerequisites

1.  **Python 3.9+** installed on your system.
2.  **Groq API Key**: You need an API key from [Groq Console](https://console.groq.com/).

---

## ⚙️ Installation

1.  **Clone the repository** (if applicable) or navigate to the project folder:
    ```bash
    cd medchat
    ```

2.  **Create and activate a virtual environment** (recommended):
    ```bash
    # Windows
    python -m venv .venv
    .venv\Scripts\activate

    # Mac/Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up Environment Variables**:
    Create a `.env` file in the root directory and add your Groq API key:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    ```

---

## 📂 Data Ingestion (Building the Knowledge Base)

Before running the chat application, you need to ingest your medical documents into the vector database.

1.  Place your medical documents (PDF or TXT files) in the `medicaldb/` folder.
    - Example: `medicaldb/medicine_guide.pdf`

2.  **Run the ingestion script**:
    ```bash
    python ingest_medical_db.py
    ```
    ✅ This will create a `vectorstore/` directory containing the FAISS index.

---

## ▶️ Running the Application

Once the database is ready, launch the chatbot:

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`.

---

## 📂 Project Structure

```
medchat/
├── .env                    # API keys and config (do not commit)
├── .gitignore             # Git ignore rules
├── app.py                  # Main Streamlit application
├── ingest_medical_db.py    # Script to create vector database
├── prompt.py               # Custom LLM System Prompts
├── requirements.txt        # Python dependencies
├── medicaldb/             # Folder for source documents (PDFs/TXTs)
└── vectorstore/           # Generated FAISS vector index
```

---

## ⚠️ Disclaimer

**MedChat is an AI assistant and does NOT replace professional medical advice.**
- The information provided is for educational purposes only.
- Always consult a qualified healthcare professional for diagnosis and treatment.
- In case of a medical emergency, contact emergency services immediately.

---

