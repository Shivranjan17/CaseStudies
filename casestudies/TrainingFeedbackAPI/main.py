from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session

from config.database import (
    engine,
    Base,
    get_db
)

from schemas.trainingfeedback_schema import (
    TrainingFeedbackCreate,
    TrainingFeedbackResponse
)

from services.trainingfeedback_service import *

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Corporate Training Feedback API"
)

@app.post(
    "/feedback",
    response_model=TrainingFeedbackResponse
)
def create_feedback_api(
        feedback:TrainingFeedbackCreate,
        db:Session=Depends(get_db)
):
    return create_feedback(db,feedback)


@app.get("/feedback")
def get_feedback_api(
        skip:int=0,
        limit:int=10,
        db:Session=Depends(get_db)
):
    return get_all_feedback(
        db,
        skip,
        limit
    )


@app.get("/feedback/{feedback_id}")
def get_feedback_by_id_api(
        feedback_id:int,
        db:Session=Depends(get_db)
):
    return get_feedback_by_id(
        db,
        feedback_id
    )


@app.put("/feedback/{feedback_id}")
def update_feedback_api(
        feedback_id:int,
        feedback:TrainingFeedbackCreate,
        db:Session=Depends(get_db)
):
    return update_feedback(
        db,
        feedback_id,
        feedback
    )


@app.delete("/feedback/{feedback_id}")
def delete_feedback_api(
        feedback_id:int,
        db:Session=Depends(get_db)
):
    return delete_feedback(
        db,
        feedback_id
    )


@app.get("/trainer/{trainer_name}")
def trainer_filter(
        trainer_name:str,
        db:Session=Depends(get_db)
):
    return get_feedback_by_trainer(
        db,
        trainer_name
    )


@app.get("/course/{course_name}")
def course_filter(
        course_name:str,
        db:Session=Depends(get_db)
):
    return get_feedback_by_course(
        db,
        course_name
    )


@app.get("/trainer-average-rating")
def trainer_average_rating(
        db:Session=Depends(get_db)
):
    return avg_trainer_rating(db)


@app.get("/low-rated-sessions")
def low_rated_session_api(
        db:Session=Depends(get_db)
):
    return low_rated_sessions(db)


@app.get("/recommendation/{course_name}")
def recommendation_api(
        course_name:str,
        db:Session=Depends(get_db)
):
    return recommendation_percentage(
        db,
        course_name
    )