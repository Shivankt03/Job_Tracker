from sqlalchemy import Column,Integer,String,ForeignKey
from app.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "user"
    id =Column(Integer, primary_key=True,index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True , nullable=False)
    hashed_password = Column(String, nullable=False)
    
    applications = relationship(
        "Application",
        back_populates= "user",
        cascade ="all, delete-orphan"
    )

class Application(Base):
    __tablename__ ="applications"
    
    id = Column(Integer,primary_key=True,index=True)
    company = Column(String,nullable=False)
    role = Column(String,nullable=False)
    status = Column(String,nullable=False)
    salary = Column(Integer,nullable=False)
    
    user_id = Column(Integer,ForeignKey("user.id"), nullable=False)
    
    user = relationship(
        "User",
        back_populates="applications"
    )
    