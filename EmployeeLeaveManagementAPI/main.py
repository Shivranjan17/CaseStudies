from fastapi import FastAPI, HTTPException
from config.database import SessionLocal, engine, Base
from services import leave_service as service
from schema.leave_schema import LeaveCreate, LeaveResponse

app = FastAPI(title="Employee Leave Management", version="1.0.0")

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Employee Leave Management System"}

@app.get("/leaves", response_model=list[LeaveResponse])
def get_all_leaves():
    db = SessionLocal()
    try:
        return service.get_all_leaves(db)
    finally:
        db.close()

@app.get("/leaves/{leave_id}", response_model=LeaveResponse)
def get_leave_by_id(leave_id: int):
    db = SessionLocal()
    try:
        leave = service.get_leave_by_id(db, leave_id)
        if leave is None:
            raise HTTPException(status_code=404, detail="Leave ID Not Found")
        return leave
    finally:
        db.close()

@app.post("/leaves", response_model=LeaveResponse)
def create_leave(leave: LeaveCreate):
    db = SessionLocal()
    try:
        return service.add_leave(db, leave)
    finally:
        db.close()

@app.delete("/leaves/{leave_id}")
def delete_leave(leave_id: int):
    db = SessionLocal()
    try:
        deleted = service.delete_leave(db, leave_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Leave ID Not Found")
        return {"message": "Leave Deleted Successfully"}
    finally:
        db.close()

@app.get("/pending-leaves", response_model=list[LeaveResponse])
def pending_leaves():
    db = SessionLocal()
    try:
        return service.get_pending_leaves(db)
    finally:
        db.close()
