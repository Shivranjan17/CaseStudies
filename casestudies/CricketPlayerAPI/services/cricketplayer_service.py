from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi import HTTPException

from models.cricketplayer_model import CricketPlayer
from config.logger import logger


def create_player(db: Session, player):

    existing = db.get(CricketPlayer, player.player_id)

    if existing:
        logger.warning(f"Duplicate Player ID {player.player_id}")
        raise HTTPException(
            status_code=409,
            detail="Player ID already exists"
        )

    new_player = CricketPlayer(**player.model_dump())

    try:
        db.add(new_player)
        db.commit()
        db.refresh(new_player)

        logger.info(
            f"Player Created : {new_player.player_id}"
        )

        return new_player

    except Exception:
        db.rollback()
        logger.exception("Error creating player")
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )



def get_all_players(
    db: Session,
    skip: int,
    limit: int
):

    return db.query(
        CricketPlayer
    ).offset(skip).limit(limit).all()

def get_player_by_id(
    db: Session,
    player_id: int
):

    player = db.get(
        CricketPlayer,
        player_id
    )

    if not player:
        logger.warning(
            f"Player {player_id} not found"
        )

        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    return player


def update_player(
    db: Session,
    player_id: int,
    updated_data
):

    player = db.get(
        CricketPlayer,
        player_id
    )

    if not player:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    for key, value in updated_data.model_dump(
            exclude_unset=True
    ).items():

        setattr(player, key, value)

    try:
        db.commit()
        db.refresh(player)

        logger.info(
            f"Player Updated {player_id}"
        )

        return player

    except Exception:
        db.rollback()
        logger.exception(
            "Update Failed"
        )

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )



def delete_player(
    db: Session,
    player_id: int
):

    player = db.get(
        CricketPlayer,
        player_id
    )

    if not player:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    try:
        db.delete(player)
        db.commit()

        logger.info(
            f"Player Deleted {player_id}"
        )

        return {
            "message":
            "Player deleted successfully"
        }

    except Exception:
        db.rollback()
        logger.exception(
            "Delete Failed"
        )

        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )



def get_players_by_team(
        db: Session,
        team_name: str
):

    return db.query(
        CricketPlayer
    ).filter(
        CricketPlayer.team_name == team_name
    ).all()


def get_all_rounders(
    db: Session
):

    return db.query(
        CricketPlayer
    ).filter(
        CricketPlayer.role == "All-Rounder",
        CricketPlayer.wickets_taken >= 10
    ).all()



def top_scorers(
    db: Session
):

    return db.query(
        CricketPlayer
    ).order_by(
        CricketPlayer.total_runs.desc()
    ).limit(5).all()


def strike_rate(
    db: Session,
    player_id: int
):

    player = db.get(
        CricketPlayer,
        player_id
    )

    if not player:
        raise HTTPException(
            status_code=404,
            detail="Player not found"
        )

    if player.balls_faced == 0:

        return {
            "player_name":
            player.player_name,
            "strike_rate": 0
        }

    sr = (
        player.total_runs /
        player.balls_faced
    ) * 100

    return {
        "player_name":
        player.player_name,
        "strike_rate":
        round(sr, 2)
    }



def team_statistics(
        db: Session
):

    return db.query(
        CricketPlayer.team_name,
        func.sum(
            CricketPlayer.total_runs
        ).label("total_runs"),

        func.sum(
            CricketPlayer.wickets_taken
        ).label("total_wickets")

    ).group_by(
        CricketPlayer.team_name
    ).all()


