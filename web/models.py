from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, autoincrement=True)  # ✅ مفتاح أساسي
    title = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)

    def __repr__(self):
        return f"<Note(id={self.id}, title={self.title})>"
