from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from sqlalchemy import text
import models
import schema
import services

app = FastAPI()
Base.metadata.create_all(bind= engine)
@app.get("/")
def test_connection (db: Session= Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message": "Kết nối thành công!"
        }
    except Exception:
        raise HTTPException (
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail= "KẾT NỐI KHÔNG THÀNH CÔNG"
        )

@app.post("/player")
def add_player (player: schema.PlayerCreate, db: Session= Depends(get_db)):
    result = services.create_player(player, db)
    return result

@app.get("/players")
def list_players (db: Session = Depends(get_db)):
    result = services.show_players(db)
    return result

@app.delete("/players, {id: int}")
def delete_player (id: int, db: Session = Depends(get_db)):
    result = services.remove_player(id, db)
    if not result:
        raise HTTPException (
            status_code= status.HTTP_404_NOT_FOUND,
            detail= "Không tìm thấy"
        )
    return {
        "status_code": 200,
        "message": "Xóa thành công"
    }

