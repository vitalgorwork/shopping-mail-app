# Shopping Mail App

Backend service built with **FastAPI** for generating unique inbox emails for users (e.g. `username@shoppingmail.app`) to use during online shopping.

## 🚀 Features

* User registration with email validation
* Automatic inbox email generation
* Async FastAPI architecture
* SQLAlchemy + SQLite (for development)
* Clean project structure

## 🛠 Tech Stack

* Python 3.11
* FastAPI
* Pydantic
* SQLAlchemy (async)
* SQLite
* Uvicorn

## 📁 Project Structure

```text
shopping-mail-app/
├── app/
│   ├── api/        # API routes
│   ├── db/         # DB session & models
│   ├── schemas/    # Pydantic schemas
│   ├── storage/    # DB access logic
│   └── main.py     # App entry point
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Setup & Run

### 1. Create virtual environment

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the app

```bash
uvicorn app.main:app --reload
```

### 4. Open API docs

* Swagger UI: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* ReDoc: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## 📌 Notes

* `.env` is not committed (see `.gitignore`)
* SQLite databases are ignored by git
* Designed for easy extension (auth, email providers, etc.)

## 🧩 Roadmap

* Email inbox provider integration
* Authentication & JWT
* PostgreSQL support
* Docker setup

---

Built with ❤️ using FastAPI
