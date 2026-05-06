from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer)
    patient_id = Column(Integer)
    time = Column(DateTime)
    status = Column(String, default="Pending")  