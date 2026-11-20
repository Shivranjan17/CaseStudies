from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class LeaveBase(BaseModel):
    employee_name: str = Field(min_length=2)
    leave_days: int = Field(ge=1, le=30)
    reason: str
    approval_status: Literal["Pending", "Approved", "Rejected"]

class LeaveCreate(LeaveBase):
    pass

class LeaveResponse(LeaveBase):
    leave_id: int
    model_config = ConfigDict(from_attributes=True)
