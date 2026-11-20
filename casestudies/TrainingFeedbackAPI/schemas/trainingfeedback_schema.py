from pydantic import BaseModel,Field
from typing import Optional
from datetime import date

class TrainingFeedbackBase(BaseModel):

    learner_name:str
    trainer_name:str
    course_name:str
    session_date:date

    content_rating:int=Field(...,ge=1,le=5)

    trainer_rating:int=Field(...,ge=1,le=5)

    hands_on_rating:int=Field(...,ge=1,le=5)

    comments:Optional[str]=None

    would_recommend:bool


class TrainingFeedbackCreate(TrainingFeedbackBase):
    feedback_id:int


class TrainingFeedbackResponse(TrainingFeedbackBase):
    feedback_id:int

    class Config:
        from_attributes=True