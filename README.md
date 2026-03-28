# 📚 Bookstore Management System

A full-stack web application for managing a bookstore inventory, featuring a **FastAPI** backend, a **Streamlit** frontend, and a **PostgreSQL** database.

## 🚀 Features
- **ISBN Identification**: Books are uniquely identified by their ISBN.
- **Quantity Tracking**: Automatically increments quantity if the same book is added again.
- **Arrival Logs**: Tracks every time a book is added with a timestamp.
- **View Books**: Dashboard to browse the current stock and quantities.

## 🛠️ Tech Stack
- **Backend:** FastAPI (Python)
- **Frontend:** Streamlit
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy

## 📂 Project Structure
```text
bookstore/
├── backend/            # API & Database logic
│   ├── db.py
│   ├── main.py
│   ├── model.py
│   ├── schemas.py
│   └── services.py
├── frontend/           # Streamlit UI
│   └── streamlit_app.py
├── requirements.txt    # Project dependencies
└── README.md
```

## ⚙️ Setup Instructions

### 1. Prerequisites
- Python 3.8+
- PostgreSQL with a database named `Bookstore`.

### 2. Environment Setup
```powershell
python -m venv myenv
.\myenv\Scripts\activate
pip install -r requirements.txt
```

## 🏃 Running the Application

### Start the Backend (FastAPI)
Run this command from the **root** folder:
```powershell
uvicorn backend.main:app --reload
```

### Start the Frontend (Streamlit)
Run this command from the **root** folder:
```powershell
streamlit run frontend/streamlit_app.py
```

---
*Organized for better maintainability and scale.*
