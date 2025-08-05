# 📝 Flask To-Do App

A simple and lightweight To-Do application built with **Flask**. This app allows users to add, delete, and manage their daily tasks in a clean web interface.

---

## 🚀 Features

- Add new tasks
- Mark tasks as completed
- Delete tasks
- Persistent storage using SQLite
- Bootstrap-based responsive UI

---

## 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML, Bootstrap
- **Database:** SQLite (via SQLAlchemy)

---

## 📦 Project Structure

flask-todo/
├── app.py # Main application file
├── models.py # (Optional) DB models
├── requirements.txt # Python dependencies
├── instance/ # SQLite database file location
├── templates/ # HTML templates
├── static/ # CSS and JS
├── pycache/ # Python cache
└── README.md


---

## ⚙️ Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/divyanshutiwari13/flask-todo.git
cd flask-todo
2. Create a virtual environment (optional but recommended)

python3 -m venv venv
source venv/bin/activate   # On Windows: venv\\Scripts\\activate
3. Install dependencies

pip install -r requirements.txt
4. Run the app

python app.py
The app will start on http://127.0.0.1:5000.

