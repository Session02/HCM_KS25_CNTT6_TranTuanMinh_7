from schema import PlayerCreate, APIResponse, success_response, fail_response
from models import TeamsModel, PlayersModel
from fastapi import status
from sqlalchemy.orm import Session

def create_player (player: PlayerCreate, db: Session):
    new_player_id = player.team_id
    existing_teams = db.query(TeamsModel.id == new_player_id).first()
    if not existing_teams:
        fail_response (status.HTTP_422_UNPROCESSABLE_CONTENT, "ID đội không tồn tại", "UNPROCESSABLE_CONTENT")
    new_player = PlayersModel (
        player_code = player.player_code,
        rating = player.rating,
        team_id = new_player_id
    )
    db.add(new_player)
    db.commit()
    db.refresh(new_player)
    return new_player


def show_players (db: Session):
    return db.query(PlayersModel).all()

def remove_player (id: int, db: Session):
    existing_player = db.query(PlayersModel.id == id).first()
    if existing_player:
        db.delete(existing_player)
        return True
    return False
    
