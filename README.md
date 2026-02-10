# 🏥 Patient History Chatbot (RAG)

AI assistant that helps doctors quickly find information inside patient medical records.

Instead of manually searching long PDFs, the chatbot can answer questions like:

- What medications is the patient taking?
- When was the last blood test?
- Any history of diabetes?

The system uses **Retrieval Augmented Generation (RAG)**.

---

## 🚨 Problem

Doctors spend valuable time navigating large patient files.

Finding:
- medications  
- lab values  
- diagnoses  
- visit dates  

can take minutes.

We reduce it to **seconds**.

---

## 💡 Solution

Upload patient records → AI reads → chatbot answers instantly.

---

## 🧠 How It Works (RAG)

Documents → Split → Embeddings → Vector DB
↓
User Question → Similarity Search → LLM → Answer


The LLM never guesses.  
It answers only from the retrieved medical context.

---

## 🧱 Tech Stack

- **LLM**: OpenAI
- **Embeddings**: OpenAI Embeddings
- **Vector Store**: FAISS
- **Framework**: LangChain
- **UI**: Streamlit
- **Language**: Python

---

## ✨ Features

✅ Patient document ingestion  
✅ Semantic search  
✅ Context-aware answers  
✅ Chat interface  
✅ Conversation memory  
✅ Modular design for upgrades  

---

## 📁 Project Structure

patient-rag-bot/
│
├── app.py
├── requirements.txt
├── .env # API key (not committed)
├── .gitignore
└── data/
└── patient_record.txt or pdf


---

## ⚙️ Setup Instructions

### 1️⃣ Clone repository

git clone <your-repo-url>
cd patient-rag-bot


---

### 2️⃣ Create virtual environment

**Windows**
python -m venv venv
venv\Scripts\activate


**Mac / Linux**
python -m venv venv
source venv/bin/activate


---

### 3️⃣ Install dependencies

pip install -r requirements.txt


---

### 4️⃣ Add OpenAI API key

Create a file named:

.env


Inside:

OPENAI_API_KEY=your_key_here


---

### 5️⃣ Run the application

streamlit run app.py


---

## 🧪 Example Questions

Try asking:

- What medications is the patient taking?
- Does the patient use insulin?
- When was the last visit?
- What are the lab results?

---

## 🏗️ What We Built in This Project

We implemented:

✔ document loading  
✔ text chunking  
✔ embeddings  
✔ vector similarity search  
✔ prompt construction  
✔ LLM answer generation  
✔ Streamlit chat UI  

This is the **foundation of modern medical copilots**.

---

## 🚀 Future Improvements

- Multi-patient database  
- File upload UI  
- Citations & page numbers  
- Timeline generation  
- Risk alerts  
- EHR integration  
- Doctor workflow automation  

---

## ⚠️ Disclaimer

This is a learning/demo project and **not a medical device**.

---

## 👨‍💻 Author

Built as part of GenAI & RAG learning journey.
