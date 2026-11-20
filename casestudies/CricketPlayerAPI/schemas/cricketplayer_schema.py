from pydantic import BaseModel, Field
from typing import Optional


class PlayerCreate(BaseModel):
    player_id: int
    player_name: str
    team_name: str
    role: str

    matches_played: int = Field(ge=0)
    total_runs: int = Field(ge=0)
    wickets_taken: int = Field(ge=0)
    balls_faced: int = Field(ge=0)
    catches: int = Field(ge=0)


class PlayerUpdate(BaseModel):

    matches_played: Optional[int] = Field(None, ge=0)
    total_runs: Optional[int] = Field(None, ge=0)
    wickets_taken: Optional[int] = Field(None, ge=0)
    balls_faced: Optional[int] = Field(None, ge=0)
    catches: Optional[int] = Field(None, ge=0)


class PlayerResponse(BaseModel):

    player_id: int
    player_name: str
    team_name: str
    role: str

    matches_played: int
    total_runs: int
    wickets_taken: int
    balls_faced: int
    catches: int

    class Config:
        from_attributes = True