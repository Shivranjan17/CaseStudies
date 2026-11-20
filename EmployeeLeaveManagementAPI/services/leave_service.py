from sqlalchemy import select
from sqlalchemy.orm import Session
from models.leave_model import EmployeeLeave

def add_leave(db: Session, data):
    leave = EmployeeLeave(**data.model_dump())
    db.add(leave)
    db.commit()
    db.refresh(leave)
    return leave

def get_all_leaves(db: Session):
    return db.scalars(select(EmployeeLeave)).all()

def get_leave_by_id(db: Session, leave_id: int):
    return db.get(EmployeeLeave, leave_id)

def delete_leave(db: Session, leave_id: int):
    leave = db.get(EmployeeLeave, leave_id)
    if leave is None:
        return False
    db.delete(leave)
    db.commit()
    return True

def get_pending_leaves(db: Session):
    return db.scalars(select(EmployeeLeave).where(EmployeeLeave.approval_status == "Pending")).all()
