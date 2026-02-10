import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


# ==============================
# UI
# ==============================
st.set_page_config(page_title="Patient History Bot", page_icon="🏥")
st.title("🏥 Patient History Chatbot")


# ==============================
# Load file
# ==============================
FILE_PATH = "data/patient_record.txt"  # change if txt

if FILE_PATH.endswith(".pdf"):
    loader = PyPDFLoader(FILE_PATH)
else:
    loader = TextLoader(FILE_PATH)

documents = loader.load()


# ==============================
# Split
# ==============================
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)


# ==============================
# Embeddings + Vector DB
# ==============================
embeddings = OpenAIEmbeddings()
db = FAISS.from_documents(docs, embeddings)


# ==============================
# LLM
# ==============================
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)


# ==============================
# Chat history
# ==============================
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# ==============================
# Ask Question
# ==============================
question = st.chat_input("Ask about the patient...")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    # 🔥 Retrieve relevant chunks
    docs = db.similarity_search(question, k=4)

    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
You are a medical assistant.
Answer ONLY from the patient record below.
If information is missing, say you don't know.

Patient Record:
{context}

Question:
{question}
"""

    with st.chat_message("assistant"):
        with st.spinner("Reading patient history..."):
            response = llm.invoke(prompt)
            answer = response.content
            st.write(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
