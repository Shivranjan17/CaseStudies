from pydantic import BaseModel
from typing import List


class TicketRequest(BaseModel):
    ticket_id: str
    employee_name: str
    department: str
    issue_description: str


class TicketResponse(BaseModel):
    ticket_id: str
    category: str
    priority: str
    issue_summary: str
    business_impact: str
    suggested_resolution_steps: List[str]
    recommended_team: str
    escalation_required: bool
    justification: str