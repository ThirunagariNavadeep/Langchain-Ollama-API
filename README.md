# Langchain-Ollama-API

📌 Overview

This project demonstrates how to build a local Generative AI application using LLAMA2 via Ollama, powered by LangChain, exposed through a FastAPI (LangServe) backend, and consumed using a Streamlit frontend.

The application provides two main capabilities:

✍️ Poem Generation

📝 Essay Generation

All inference runs locally, with no external API keys required.

🧠 Tech Stack

LLM: LLAMA2 (via Ollama)

Backend: FastAPI + LangServe

LLM Orchestration: LangChain

Frontend: Streamlit

Language: Python 3.10+

✨ Features

✅ Fully local LLM inference (offline-friendly)

✅ REST API endpoints for text generation

✅ Separate routes for poems and essays

✅ Interactive Streamlit UI

✅ Clean and modular codebase

✅ Portfolio & interview ready

📂 Project Structure
.
├── app.py          # FastAPI + LangServe backend
├── client.py       # Streamlit frontend client
├── requirements.txt
└── README.md

⚙️ Prerequisites

Make sure you have the following installed:

Python 3.10+

Ollama

LLAMA2 model

Install Ollama & pull model
ollama run llama2


(Keep Ollama running in the background)

📦 Installation
1️⃣ Clone the repository
git clone https://github.com/your-username/langchain-ollama-api.git
cd langchain-ollama-api

2️⃣ Create & activate virtual environment
python -m venv .venv
.venv\Scripts\activate    # Windows
# source .venv/bin/activate  # macOS/Linux

3️⃣ Install dependencies
pip install -r requirements.txt

▶️ Running the Application
Step 1: Start Ollama (required)
ollama run llama2

Step 2: Start FastAPI backend
uvicorn app:app --reload


📍 API will be available at:

http://127.0.0.1:8000


📍 Swagger docs:

http://127.0.0.1:8000/docs

Step 3: Start Streamlit frontend
streamlit run client.py
Learning Outcomes

Understanding LangChain prompt pipelines

Serving LLMs via FastAPI

Using LangServe for model routing

Connecting backend APIs to Streamlit

Working with local LLMs using Ollama


📍 Streamlit UI:

http://localhost:8501
