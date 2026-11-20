from sqlalchemy import Column, Integer, String
from config.database import Base

class EmployeeLeave(Base):
    __tablename__ = "EmployeeLeave"

    leave_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    employee_name = Column(String(100), nullable=False)
    leave_days = Column(Integer, nullable=False)
    reason = Column(String(200), nullable=False)
    approval_status = Column(String(20), nullable=False)
