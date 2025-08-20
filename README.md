# 📝 Note App with Flask & Docker

## Overview
This is a **Note-Taking Web Application** built with **Flask** and **SQLAlchemy**, using **MySQL** as the database.  
It allows users to:
- ✨ Add new notes
- 🗑️ Delete existing notes
- 📄 View all notes

The project is containerized using **Docker Compose**, making deployment on any server easy and consistent.

---

## 🚀 Technologies
| Technology | Purpose |
|------------|---------|
| Python 3   | Backend logic |
| Flask      | Web framework |
| SQLAlchemy | Database ORM |
| MySQL      | Database |
| SQLite     | Local testing database |
| Docker & Docker Compose | Containerization & orchestration |
| HTML & CSS | Frontend |

---

## 📂 Project Structure
note-app/
│── app/ # Flask application code
│── docker-compose.yml
│── Dockerfile
│── config.py
│── models.py
│── requirements.txt
│── screenshots/ # Images of running app
│── README.md 

---

## 🛠️ Local Setup
1. Open terminal in project folder:
```bash
cd note-app/web
Create and activate virtual environment:
python -m venv venv
.\venv\Scripts\activate    # Windows
# source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt


Run the application:

python app.py


Open your browser:

http://127.0.0.1:8000

🐳 Docker Setup

Build containers:

docker-compose build


Start containers:

docker-compose up


Access the app:

http://localhost:8000 
