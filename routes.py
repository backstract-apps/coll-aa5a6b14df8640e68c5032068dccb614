from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/players/')
async def get_players(db: Session = Depends(get_db)):
    try:
        return await service.get_players(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/players/player_id')
async def get_players_player_id(player_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_players_player_id(db, player_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/players/')
async def post_players(raw_data: schemas.PostPlayers, db: Session = Depends(get_db)):
    try:
        return await service.post_players(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/players/player_id/')
async def put_players_player_id(raw_data: schemas.PutPlayersPlayerId, db: Session = Depends(get_db)):
    try:
        return await service.put_players_player_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/players/player_id')
async def delete_players_player_id(player_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_players_player_id(db, player_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/money_movements/')
async def get_money_movements(db: Session = Depends(get_db)):
    try:
        return await service.get_money_movements(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/money_movements/movement_id')
async def get_money_movements_movement_id(movement_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_money_movements_movement_id(db, movement_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/money_movements/')
async def post_money_movements(raw_data: schemas.PostMoneyMovements, db: Session = Depends(get_db)):
    try:
        return await service.post_money_movements(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/money_movements/movement_id/')
async def put_money_movements_movement_id(raw_data: schemas.PutMoneyMovementsMovementId, db: Session = Depends(get_db)):
    try:
        return await service.put_money_movements_movement_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/money_movements/movement_id')
async def delete_money_movements_movement_id(movement_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_money_movements_movement_id(db, movement_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hands/')
async def get_hands(db: Session = Depends(get_db)):
    try:
        return await service.get_hands(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hands/hand_id')
async def get_hands_hand_id(hand_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_hands_hand_id(db, hand_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/hands/')
async def post_hands(raw_data: schemas.PostHands, db: Session = Depends(get_db)):
    try:
        return await service.post_hands(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/hand_participants/')
async def post_hand_participants(raw_data: schemas.PostHandParticipants, db: Session = Depends(get_db)):
    try:
        return await service.post_hand_participants(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/hands/hand_id/')
async def put_hands_hand_id(raw_data: schemas.PutHandsHandId, db: Session = Depends(get_db)):
    try:
        return await service.put_hands_hand_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/hands/hand_id')
async def delete_hands_hand_id(hand_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_hands_hand_id(db, hand_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hand_participants/')
async def get_hand_participants(db: Session = Depends(get_db)):
    try:
        return await service.get_hand_participants(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/hand_participants/id')
async def get_hand_participants_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_hand_participants_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/hand_participants/id/')
async def put_hand_participants_id(raw_data: schemas.PutHandParticipantsId, db: Session = Depends(get_db)):
    try:
        return await service.put_hand_participants_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/hand_participants/id')
async def delete_hand_participants_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_hand_participants_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

