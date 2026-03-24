"""
RAG-based HR Policy Chatbot
============================
A conversational chatbot that answers questions from the Nestlé HR Policy PDF
using a Retrieval-Augmented Generation (RAG) pipeline.

Tech Stack:
  - LLM: OpenAI GPT-3.5 Turbo
  - Embeddings: OpenAI Embeddings
  - Vector DB: ChromaDB (in-memory)
  - Document Loader: PyPDFLoader (LangChain)
  - UI: Gradio
"""

import os
import gradio as gr

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# ──────────────────────────────────────────────
# 1. Environment Setup
# ──────────────────────────────────────────────
# Ensure the OpenAI API key is set as an environment variable.
# Example (PowerShell): $env:OPENAI_API_KEY = "sk-..."

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise EnvironmentError(
        "Please set the OPENAI_API_KEY environment variable.\n"
        "  PowerShell:  $env:OPENAI_API_KEY = 'sk-...'\n"
        "  CMD:         set OPENAI_API_KEY=sk-..."
    )

# ──────────────────────────────────────────────
# 2. Document Processing
# ──────────────────────────────────────────────
PDF_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "the_nestle_hr_policy_pdf_2012.pdf")

print(f"📄 Loading PDF from: {os.path.abspath(PDF_PATH)}")
loader = PyPDFLoader(PDF_PATH)
documents = loader.load()
print(f"   → Loaded {len(documents)} page(s).")

# Split into manageable chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = text_splitter.split_documents(documents)
print(f"   → Split into {len(chunks)} chunks.")

# ──────────────────────────────────────────────
# 3. Vectorization — Embeddings + ChromaDB
# ──────────────────────────────────────────────
CHROMA_PERSIST_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)

# Reuse persisted vector store if it already exists (saves OpenAI API credits)
if os.path.exists(CHROMA_PERSIST_DIR):
    print("🧠 Loading existing ChromaDB vector store from disk...")
    vectorstore = Chroma(persist_directory=CHROMA_PERSIST_DIR, embedding_function=embeddings)
else:
    print("🧠 Creating embeddings and building ChromaDB vector store...")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )

retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
print("   → Vector store ready.")

# ──────────────────────────────────────────────
# 4. QA System & Prompting
# ──────────────────────────────────────────────
PROMPT_TEMPLATE = """You are an expert HR assistant for Nestlé. Use ONLY the 
following pieces of context extracted from the Nestlé HR Policy document to 
answer the question. If the answer is not contained in the context, say 
"I'm sorry, I couldn't find that information in the Nestlé HR Policy document."

Context:
{context}

Question: {question}

Helpful Answer:"""

prompt = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["context", "question"],
)

llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    temperature=0,
    openai_api_key=OPENAI_API_KEY,
)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=False,
    chain_type_kwargs={"prompt": prompt},
)

print("✅ QA chain initialized.")

# ──────────────────────────────────────────────
# 5. Gradio Interface
# ──────────────────────────────────────────────

def respond(message, chat_history):
    """Handle a user message and return the assistant's response."""
    result = qa_chain.invoke({"query": message})
    answer = result["result"]
    chat_history.append((message, answer))
    return "", chat_history


with gr.Blocks(
    title="Nestlé HR Policy Chatbot",
    theme=gr.themes.Soft(),
) as demo:
    gr.Markdown(
        """
        # 🏢 Nestlé HR Policy Chatbot
        Ask any question about the **Nestlé HR Policy (2012)** and get instant, 
        AI-powered answers grounded in the actual policy document.
        """
    )

    chatbot = gr.Chatbot(
        label="Chat",
        height=480,
        bubble_full_width=False,
    )
    msg = gr.Textbox(
        placeholder="Type your question here... e.g. 'What is Nestlé's policy on employee safety?'",
        label="Your Question",
        scale=7,
    )
    clear = gr.ClearButton([msg, chatbot], value="🗑️ Clear Chat")

    msg.submit(respond, [msg, chatbot], [msg, chatbot])

if __name__ == "__main__":
    print("🚀 Launching Gradio interface...")
    demo.launch()
