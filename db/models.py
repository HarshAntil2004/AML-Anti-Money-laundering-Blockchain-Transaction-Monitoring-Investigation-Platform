from sqlalchemy import Column, Integer, String, Float, DateTime, Index, ForeignKey, JSON 
from sqlalchemy.orm import relationship

from .database import Base


class BlockDB(Base):
    __tablename__ = "blocks"

    id = Column(Integer, primary_key=True)
    index = Column(Integer)
    hash = Column(String)
    previous_hash = Column(String)
    timestamp = Column(Float)

    transactions = relationship("TransactionDB", back_populates="block")
    aml_flags = relationship("AMLFlagDB", back_populates="block")


class TransactionDB(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)
    sender = Column(String)
    receiver = Column(String)
    amount = Column(Float)
    timestamp = Column(Float)
    signature = Column(String)

    block_id = Column(Integer, ForeignKey("blocks.id"))
    block = relationship("BlockDB", back_populates="transactions")
    __table_args__ = (
    Index("ix_sender", "sender"),
    Index("ix_receiver", "receiver"),
    Index("ix_timestamp", "timestamp"),
)



from datetime import datetime

from sqlalchemy.orm import relationship


class AMLFlagDB(Base):
    __tablename__ = "aml_flags"

    id = Column(Integer, primary_key=True)

    wallet = Column(String, index=True)

    score = Column(Float)
    reason = Column(String)

    suspicious = Column(Integer, default=1)

    block_id = Column(Integer, ForeignKey("blocks.id"), nullable=True)
    block = relationship("BlockDB", back_populates="aml_flags")

    created_at = Column(DateTime, default=datetime.utcnow)
