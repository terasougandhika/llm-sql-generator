# 🧠 LLM-Powered SQL Generator (Local & Free)

Convert natural-language questions into safe, executable SQL using a **local LLM** (Ollama) and **DuckDB** — no paid APIs, no cloud dependencies.

This project demonstrates how LLMs can be safely integrated into modern **data engineering workflows** with schema grounding, SQL validation, auto-repair, and observability.

---

## 🚀 Features
- Natural language → SQL generation using **local LLMs** (Llama 3 / Mistral)
- **Schema-aware prompting** to reduce hallucinations
- **SELECT-only SQL guard** for safety
- **Auto-repair loop** on SQL execution failure
- Query execution on **DuckDB**
- **Run logging** (question, model, SQL, status, errors)
- Interactive **Streamlit UI**

---

## 🏗️ Architecture

User Question  
→ Streamlit UI  
→ Schema Extraction  
→ Local LLM (Ollama)  
→ SQL Validation  
→ DuckDB Execution  
→ Results + Logs  

---

## 🛠️ Tech Stack
- Python
- Streamlit
- DuckDB
- Ollama (local LLM)
- sqlparse
- Pandas

---

## ⚙️ Setup (Local)

### 1. Install Ollama
```bash
ollama pull llama3.1
ollama serve
