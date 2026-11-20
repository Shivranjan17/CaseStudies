from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException
from models.trainingfeedback_model import TrainingFeedback
from config.logger import logger


def create_feedback(db:Session,feedback):

    existing = db.get(
        TrainingFeedback,
        feedback.feedback_id
    )

    if existing:
        logger.warning(
            f"Duplicate feedback id {feedback.feedback_id}"
        )
        raise HTTPException(
            status_code=409,
            detail="Feedback ID already exists"
        )

    try:
        db_feedback = TrainingFeedback(**feedback.model_dump())

        db.add(db_feedback)
        db.commit()
        db.refresh(db_feedback)

        logger.info(
            f"Feedback {feedback.feedback_id} created"
        )

        return db_feedback

    except Exception:
        db.rollback()
        logger.exception("Create feedback error")
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )


def get_feedback_by_id(
        db:Session,
        feedback_id:int
):
    feedback = db.get(
        TrainingFeedback,
        feedback_id
    )

    if not feedback:
        logger.warning(
            f"Feedback {feedback_id} not found"
        )

        raise HTTPException(
            status_code=404,
            detail="Feedback not found"
        )

    return feedback


def get_all_feedback(
        db:Session,
        skip:int=0,
        limit:int=10
):
    return db.query(
        TrainingFeedback
    ).offset(skip).limit(limit).all()


def update_feedback(
        db:Session,
        feedback_id:int,
        updated_data
):
    feedback = get_feedback_by_id(
        db,
        feedback_id
    )

    for key,value in updated_data.model_dump().items():
        setattr(feedback,key,value)

    try:
        db.commit()
        db.refresh(feedback)

        logger.info(
            f"Feedback {feedback_id} updated"
        )

        return feedback

    except Exception:
        db.rollback()
        logger.exception(
            "Update feedback error"
        )

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )


def delete_feedback(
        db:Session,
        feedback_id:int
):

    feedback = get_feedback_by_id(
        db,
        feedback_id
    )

    try:
        db.delete(feedback)
        db.commit()

        logger.info(
            f"Feedback {feedback_id} deleted"
        )

        return {
            "message":"Feedback deleted successfully"
        }

    except Exception:
        db.rollback()
        logger.exception(
            "Delete feedback error"
        )

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )


def get_feedback_by_trainer(
        db:Session,
        trainer_name:str
):
    return db.query(
        TrainingFeedback
    ).filter(
        TrainingFeedback.trainer_name == trainer_name
    ).all()


def get_feedback_by_course(
        db:Session,
        course_name:str
):
    return db.query(
        TrainingFeedback
    ).filter(
        TrainingFeedback.course_name == course_name
    ).all()


def avg_trainer_rating(db:Session):

    result = db.query(
        TrainingFeedback.trainer_name,
        func.avg(
            TrainingFeedback.trainer_rating
        ).label("average_rating")
    ).group_by(
        TrainingFeedback.trainer_name
    ).all()

    return result


def low_rated_sessions(db:Session):

    return db.query(
        TrainingFeedback
    ).filter(
        (TrainingFeedback.content_rating <=2) |
        (TrainingFeedback.trainer_rating <=2) |
        (TrainingFeedback.hands_on_rating <=2)
    ).all()


def recommendation_percentage(
        db:Session,
        course_name:str
):

    total = db.query(
        TrainingFeedback
    ).filter(
        TrainingFeedback.course_name == course_name
    ).count()

    if total == 0:
        return {
            "course_name":course_name,
            "recommendation_percentage":0
        }

    recommended = db.query(
        TrainingFeedback
    ).filter(
        TrainingFeedback.course_name == course_name,
        TrainingFeedback.would_recommend == True
    ).count()

    percentage = round(
        (recommended/total)*100,
        2
    )

    return {
        "course_name":course_name,
        "recommendation_percentage":percentage
    }