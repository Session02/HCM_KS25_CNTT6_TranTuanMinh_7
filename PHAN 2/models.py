from database import Base
from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship

class TeamsModel (Base):
    __tablename__ = "teams"
    id = Column (Integer, primary_key=True, autoincrement=True)
    name = Column (String(50), unique=True, nullable=False)

class PlayersModel (Base):
    __tablename__ = "players"
    id = Column (Integer, primary_key=True, autoincrement=True)
    player_code = Column (String(50), unique=True, nullable=False)
    rating = Column (Float, nullable=False)
    team_id = Column(Integer, ForeignKey("teams.id"))