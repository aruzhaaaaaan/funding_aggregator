from sqlalchemy import Column, Integer, String, Boolean, DateTime, func, Text
from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    is_admin = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Grant(Base):
    __tablename__ = "grants"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    organization = Column(String(255), nullable=True, index=True)
    amount_min = Column(Integer, nullable=True)
    amount_max = Column(Integer, nullable=True)
    currency = Column(String(16), nullable=True)
    deadline = Column(DateTime(timezone=True), nullable=True)
    url = Column(String(1024), nullable=True)
    tags = Column(String(512), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

