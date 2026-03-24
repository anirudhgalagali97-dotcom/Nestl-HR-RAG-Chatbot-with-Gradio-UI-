# 🏢 AI-Powered HR Assistant: Nestlé Policy Chatbot

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat&logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5_Turbo-12A4A4?style=flat&logo=openai&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-0.1.0-1A1A1A?style=flat&logo=chainlink&logoColor=white)
![Gradio](https://img.shields.io/badge/Gradio-4.0+-purple?style=flat&logo=gradio&logoColor=white)

</div>

## 📋 Overview

This project is a **Retrieval-Augmented Generation (RAG)** chatbot designed to answer HR-related queries based on the **Nestlé HR Policy (2012)**. It leverages the power of large language models (LLMs) combined with semantic search over a vector database to provide accurate, context-aware responses to employee questions.

The chatbot processes the Nestlé HR Policy PDF, creates embeddings for efficient retrieval, and uses a question-answering chain to generate responses grounded in the policy document.

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Language Model** | OpenAI GPT-3.5 Turbo |
| **Embeddings** | OpenAI Embeddings (text-embedding-ada-002) |
| **Vector Database** | ChromaDB (persistent, in-memory capable) |
| **Document Loader** | PyPDFLoader (LangChain) |
| **Framework** | LangChain |
| **UI Framework** | Gradio |
| **Programming Language** | Python 3.11+ |

---

## 🚀 Setup & Installation

### Prerequisites

- Python 3.11 or higher
- OpenAI API key

### Steps

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set your OpenAI API key**

   Create a `.env` file in the project root and add:

   ```
   OPENAI_API_KEY=sk-your-api-key-here
   ```

   Or set it via environment variable:

   - **Windows (PowerShell):**
     ```powershell
     $env:OPENAI_API_KEY = "sk-your-api-key-here"
     ```

   - **Windows (CMD):**
     ```cmd
     set OPENAI_API_KEY=sk-your-api-key-here
     ```

   - **Linux/macOS:**
     ```bash
     export OPENAI_API_KEY="sk-your-api-key-here"
     ```

---

## 💻 Usage

1. **Run the application**

   ```bash
   python app.py
   ```

2. **Access the Gradio interface**

   Once the application launches, open your browser and navigate to:
   ```
   http://127.0.0.1:7860
   ```

3. **Ask questions**

   Type your HR-related questions into the chat interface. For example:
   - *"What is Nestlé's policy on employee safety?"*
   - *"What are the leave entitlements for employees?"*
   - *"Does Nestlé provide training and development opportunities?"*

   The chatbot will provide accurate answers based on the Nestlé HR Policy document.

---

## 📁 Project Structure

```
├── app.py                           # Main application file
├── requirements.txt                 # Python dependencies
├── the_nestle_hr_policy_pdf_2012.pdf  # Source document
├── chroma_db/                      # Vector database (generated at runtime)
├── .gitignore                      # Git ignore rules
└── README.md                       # This file
```

---

## 🔐 Security Notes

- The `.env` file and `chroma_db/` folder are excluded from version control to protect sensitive data.
- Never commit your OpenAI API key to version control.
- The vector database is rebuilt only if not already present, saving API credits on subsequent runs.

---

## 📄 License

This project is for educational and portfolio purposes. The Nestlé HR Policy PDF is used as a demonstration document.