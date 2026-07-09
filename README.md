# SmartOps AI Assistant

An AI-powered Operations Intelligence Assistant that routes natural language operational queries to backend data sources using **Groq LLM**, **FastAPI**, **SQLite**, and **DuckDB**.

---

##  Features

-  LLM-powered function selection
-  FastAPI backend
-  Streamlit frontend
-  SQLite for transactional data
-  DuckDB for analytics
-  AI-generated explanations
-  Modular architecture

---

#  Dashboard

![Dashboard](assets/dashboard.png)

---

#  System Architecture

![Architecture](assets/architecture.png)

---

#  Sequence Diagram

![Sequence Diagram](assets/sequence.png)

---


#  Tech Stack

| Layer | Technology |
|--------|------------|
| Frontend | Streamlit |
| Backend | FastAPI |
| AI | Groq LLM |
| Database | SQLite |
| Analytics | DuckDB |
| Language | Python |

---

#  Project Structure

```text
backend/
frontend/
data/
assets/
README.md
requirements.txt
```

---

#  Example Queries

```
Show failed payments

Show API error logs

Show deployment history

Show recent deployments

Show slow API requests
```

---

#  Future Improvements

- [ ] TF-IDF Intent Classification
- [ ] Logistic Regression Router
- [ ] Isolation Forest
- [ ] Hybrid ML + LLM Routing
- [ ] Dashboard Analytics
- [ ] Multi-function Reasoning

---

#  How It Works

1. User enters a natural language query.
2. Streamlit sends the query to the FastAPI backend.
3. FastAPI forwards the request to the Query Router.
4. The Groq LLM determines which backend function should be executed.
5. The Router calls the corresponding function.
6. SQLite or DuckDB retrieves the requested data. (For example purposes there is a sample database that has been provided)
7. The retrieved results are sent back to the LLM.
8. The LLM generates a concise explanation.
9. FastAPI returns the response.
10. Streamlit displays both the data and the explanation.

---

#  Installation

Clone the repository

```bash
git clone https://github.com/yourusername/SmartOps-AI-Assistant.git

cd SmartOps-AI-Assistant
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder

```env
GROQ_API_KEY=your_api_key_here

MODEL_NAME=llama-3.3-70b-versatile
TEMPERATURE=0
MAX_TOKENS=1000
```

Generate the databases

```bash
python -m backend.sqlsetup

python -m backend.duckdbsetup
```

Start the backend

```bash
python -m uvicorn backend.main:app --reload
```

Start the frontend

```bash
python -m streamlit run frontend/app.py
```

---

