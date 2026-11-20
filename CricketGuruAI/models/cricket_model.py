from pydantic import BaseModel, Field


class CricketRequest(BaseModel):

    user_name: str = Field(min_length=2)

    knowledge_level: str

    question: str = Field(min_length=5)


class CricketResponse(BaseModel):

    user_name: str

    role: str

    answer: str