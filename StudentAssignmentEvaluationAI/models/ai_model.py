from pydantic import BaseModel
from typing import List


class AssignmentRequest(BaseModel):
    student_name: str
    course_name: str
    assignment_title: str
    assignment_description: str
    evaluation_criteria: List[str]


class AssignmentResponse(BaseModel):
    student_name: str
    overall_assessment: str
    demonstrated_skills: List[str]
    gaps_or_missing_evidence: List[str]
    improvement_suggestions: List[str]
    next_practice_tasks: List[str]
    feedback_summary: str