from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from datetime import datetime
from .database import Base

class AMLCaseDB(Base):
    __tablename__ = "aml_cases"

    id = Column(Integer, primary_key=True)
    wallet = Column(String, index=True)
    case_type = Column(String)
    severity = Column(Float)

    reason = Column(String)
    opened_at = Column(DateTime, default=datetime.utcnow)

    status = Column(String, default="OPEN")
