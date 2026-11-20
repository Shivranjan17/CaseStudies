from pydantic import BaseModel


class LearnerProgressAnalysis(BaseModel):

    completion_percentage: float

    learning_level: str

    strong_topics: list[str]

    weak_topics: list[str]

    readiness_score: float

    improvement_priority: str