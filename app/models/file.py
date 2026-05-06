from sqlalchemy import Column, Integer, String
from app.database import Base

class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True)
    filename = Column(String)
    content_type = Column(String)
    size = Column(Integer)