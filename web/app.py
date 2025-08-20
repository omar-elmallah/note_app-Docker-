import os
from flask import Flask, render_template, redirect, url_for, request, flash
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from config import Config
from models import Base, Note


engine = create_engine(Config.SQLALCHEMY_DATABASE_URI, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine)


app = Flask(__name__)
app.config.from_object(Config)


@app.get("/")
def index():
    session = SessionLocal()
    try:
        notes = session.query(Note).order_by(Note.id.desc()).all()
        return render_template("index.html", notes=notes)
    finally:
        session.close()


@app.get("/add")
def add_get():
    return render_template("add.html")


@app.post("/add")
def add_post():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    if not title or not content:
        flash("العنوان والمحتوى مطلوبان")
        return redirect(url_for("add_get"))

    session = SessionLocal()
    try:
        session.add(Note(title=title, content=content))
        session.commit()
        flash("تمت إضافة الملاحظة ✨")
    finally:
        session.close()
    return redirect(url_for("index"))


@app.post("/delete/<int:note_id>")
def delete_note(note_id: int):
    session = SessionLocal()
    try:
        session.execute(text("DELETE FROM notes WHERE id=:id"), {"id": note_id})
        session.commit()
        flash("تم حذف الملاحظة 🗑️")
    finally:
        session.close()
    return redirect(url_for("index"))
# تأكد إن الجداول اتعملت
Base.metadata.create_all(engine)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)