from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from config.database import Base, engine, get_db

from schemas.cricketplayer_schema import (
    PlayerCreate,
    PlayerUpdate,
    PlayerResponse
)

from services.cricketplayer_service import (
    create_player,
    get_all_players,
    get_player_by_id,
    update_player,
    delete_player,
    get_players_by_team,
    get_all_rounders,
    top_scorers,
    strike_rate,
    team_statistics
)

app = FastAPI(
    title="Cricket Player Statistics API"
)

# Create tables
Base.metadata.create_all(bind=engine)



# 1. Register New Player

@app.post(
    "/players",
    response_model=PlayerResponse
)
def register_player(
    player: PlayerCreate,
    db: Session = Depends(get_db)
):
    return create_player(db, player)


# 2. List All Players with Pagination

@app.get(
    "/players",
    response_model=list[PlayerResponse]
)
def list_players(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return get_all_players(
        db,
        skip,
        limit
    )


# 3. Find Player by ID

@app.get(
    "/players/{player_id}",
    response_model=PlayerResponse
)
def get_player(
    player_id: int,
    db: Session = Depends(get_db)
):
    return get_player_by_id(
        db,
        player_id
    )


# 4. Update Player Statistics

@app.put(
    "/players/{player_id}",
    response_model=PlayerResponse
)
def update_player_stats(
    player_id: int,
    player: PlayerUpdate,
    db: Session = Depends(get_db)
):
    return update_player(
        db,
        player_id,
        player
    )



# 5. Delete Player

@app.delete(
    "/players/{player_id}"
)
def remove_player(
    player_id: int,
    db: Session = Depends(get_db)
):
    return delete_player(
        db,
        player_id
    )



# 6. Filter Players By Team

@app.get("/team/{team_name}")
def team_players(
    team_name: str,
    db: Session = Depends(get_db)
):
    return get_players_by_team(
        db,
        team_name
    )


# 7. All-Rounders With 10+ Wickets

@app.get("/all-rounders")
def all_rounders(
    db: Session = Depends(get_db)
):
    return get_all_rounders(db)


# 8. Top Five Run Scorers

@app.get("/top-scorers")
def top_five_scorers(
    db: Session = Depends(get_db)
):
    return top_scorers(db)



# 9. Batting Strike Rate

@app.get("/strike-rate/{player_id}")
def player_strike_rate(
    player_id: int,
    db: Session = Depends(get_db)
):
    return strike_rate(
        db,
        player_id
    )



# 10. Team Statistics

@app.get("/team-stats")
def team_stats(
    db: Session = Depends(get_db)
):
    return team_statistics(db)