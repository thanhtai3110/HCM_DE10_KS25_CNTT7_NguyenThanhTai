from sqlalchemy import Column,Integer,String,Float
from database import Base

class EmployeeModel(Base):
    __tablename__ ="employees"
    id = Column(Integer,primary_key=True,autoincrement=True)
    full_name = Column(String(255),nullable=False)
    department = Column(String(100),nullable=False)
    position = Column(String(125),nullable=False)
    salary = Column(Float,nullable=False)