from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_players(db: Session):

    query = db.query(models.Players)

    players_all = query.all()
    players_all = (
        [new_data.to_dict() for new_data in players_all] if players_all else players_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_all": players_all},
    }
    return res


async def get_players_player_id(db: Session, player_id: int):

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.player_id == player_id))

    players_one = query.first()

    players_one = (
        (
            players_one.to_dict()
            if hasattr(players_one, "to_dict")
            else vars(players_one)
        )
        if players_one
        else players_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_one": players_one},
    }
    return res


async def post_players(db: Session, raw_data: schemas.PostPlayers):
    name: str = raw_data.name
    balance: float = raw_data.balance

    record_to_be_added = {"name": name, "balance": balance}
    new_players = models.Players(**record_to_be_added)
    db.add(new_players)
    db.commit()
    db.refresh(new_players)
    players_inserted_record = new_players.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_inserted_record": players_inserted_record},
    }
    return res


async def put_players_player_id(db: Session, raw_data: schemas.PutPlayersPlayerId):
    player_id: int = raw_data.player_id
    name: str = raw_data.name
    balance: float = raw_data.balance

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.player_id == player_id))
    players_edited_record = query.first()

    if players_edited_record:
        for key, value in {
            "name": name,
            "balance": balance,
            "player_id": player_id,
        }.items():
            setattr(players_edited_record, key, value)

        db.commit()
        db.refresh(players_edited_record)

        players_edited_record = (
            players_edited_record.to_dict()
            if hasattr(players_edited_record, "to_dict")
            else vars(players_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_edited_record": players_edited_record},
    }
    return res


async def delete_players_player_id(db: Session, player_id: int):

    query = db.query(models.Players)
    query = query.filter(and_(models.Players.player_id == player_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        players_deleted = record_to_delete.to_dict()
    else:
        players_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"players_deleted": players_deleted},
    }
    return res


async def get_money_movements(db: Session):

    query = db.query(models.MoneyMovements)

    money_movements_all = query.all()
    money_movements_all = (
        [new_data.to_dict() for new_data in money_movements_all]
        if money_movements_all
        else money_movements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"money_movements_all": money_movements_all},
    }
    return res


async def get_money_movements_movement_id(db: Session, movement_id: int):

    query = db.query(models.MoneyMovements)
    query = query.filter(and_(models.MoneyMovements.movement_id == movement_id))

    money_movements_one = query.first()

    money_movements_one = (
        (
            money_movements_one.to_dict()
            if hasattr(money_movements_one, "to_dict")
            else vars(money_movements_one)
        )
        if money_movements_one
        else money_movements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"money_movements_one": money_movements_one},
    }
    return res


async def post_money_movements(db: Session, raw_data: schemas.PostMoneyMovements):
    player_id: int = raw_data.player_id
    amount: float = raw_data.amount
    type: str = raw_data.type
    timestamp: str = raw_data.timestamp

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "player_id": player_id,
        "timestamp": timestamp,
    }
    new_money_movements = models.MoneyMovements(**record_to_be_added)
    db.add(new_money_movements)
    db.commit()
    db.refresh(new_money_movements)
    money_movements_inserted_record = new_money_movements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"money_movements_inserted_record": money_movements_inserted_record},
    }
    return res


async def put_money_movements_movement_id(
    db: Session, raw_data: schemas.PutMoneyMovementsMovementId
):
    movement_id: int = raw_data.movement_id
    player_id: int = raw_data.player_id
    amount: float = raw_data.amount
    type: str = raw_data.type
    timestamp: str = raw_data.timestamp

    query = db.query(models.MoneyMovements)
    query = query.filter(and_(models.MoneyMovements.movement_id == movement_id))
    money_movements_edited_record = query.first()

    if money_movements_edited_record:
        for key, value in {
            "type": type,
            "amount": amount,
            "player_id": player_id,
            "timestamp": timestamp,
            "movement_id": movement_id,
        }.items():
            setattr(money_movements_edited_record, key, value)

        db.commit()
        db.refresh(money_movements_edited_record)

        money_movements_edited_record = (
            money_movements_edited_record.to_dict()
            if hasattr(money_movements_edited_record, "to_dict")
            else vars(money_movements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"money_movements_edited_record": money_movements_edited_record},
    }
    return res


async def delete_money_movements_movement_id(db: Session, movement_id: int):

    query = db.query(models.MoneyMovements)
    query = query.filter(and_(models.MoneyMovements.movement_id == movement_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        money_movements_deleted = record_to_delete.to_dict()
    else:
        money_movements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"money_movements_deleted": money_movements_deleted},
    }
    return res


async def get_hands(db: Session):

    query = db.query(models.Hands)

    hands_all = query.all()
    hands_all = (
        [new_data.to_dict() for new_data in hands_all] if hands_all else hands_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_all": hands_all},
    }
    return res


async def get_hands_hand_id(db: Session, hand_id: int):

    query = db.query(models.Hands)
    query = query.filter(and_(models.Hands.hand_id == hand_id))

    hands_one = query.first()

    hands_one = (
        (hands_one.to_dict() if hasattr(hands_one, "to_dict") else vars(hands_one))
        if hands_one
        else hands_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_one": hands_one},
    }
    return res


async def post_hands(db: Session, raw_data: schemas.PostHands):
    summary: str = raw_data.summary
    played_at: str = raw_data.played_at

    record_to_be_added = {"summary": summary, "played_at": played_at}
    new_hands = models.Hands(**record_to_be_added)
    db.add(new_hands)
    db.commit()
    db.refresh(new_hands)
    hands_inserted_record = new_hands.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_inserted_record": hands_inserted_record},
    }
    return res


async def post_hand_participants(db: Session, raw_data: schemas.PostHandParticipants):
    hand_id: int = raw_data.hand_id
    player_id: int = raw_data.player_id

    record_to_be_added = {"hand_id": hand_id, "player_id": player_id}
    new_hand_participants = models.HandParticipants(**record_to_be_added)
    db.add(new_hand_participants)
    db.commit()
    db.refresh(new_hand_participants)
    hand_participants_inserted_record = new_hand_participants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "hand_participants_inserted_record": hand_participants_inserted_record
        },
    }
    return res


async def put_hands_hand_id(db: Session, raw_data: schemas.PutHandsHandId):
    hand_id: int = raw_data.hand_id
    summary: str = raw_data.summary
    played_at: str = raw_data.played_at

    query = db.query(models.Hands)
    query = query.filter(and_(models.Hands.hand_id == hand_id))
    hands_edited_record = query.first()

    if hands_edited_record:
        for key, value in {
            "hand_id": hand_id,
            "summary": summary,
            "played_at": played_at,
        }.items():
            setattr(hands_edited_record, key, value)

        db.commit()
        db.refresh(hands_edited_record)

        hands_edited_record = (
            hands_edited_record.to_dict()
            if hasattr(hands_edited_record, "to_dict")
            else vars(hands_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_edited_record": hands_edited_record},
    }
    return res


async def delete_hands_hand_id(db: Session, hand_id: int):

    query = db.query(models.Hands)
    query = query.filter(and_(models.Hands.hand_id == hand_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        hands_deleted = record_to_delete.to_dict()
    else:
        hands_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hands_deleted": hands_deleted},
    }
    return res


async def get_hand_participants(db: Session):

    query = db.query(models.HandParticipants)

    hand_participants_all = query.all()
    hand_participants_all = (
        [new_data.to_dict() for new_data in hand_participants_all]
        if hand_participants_all
        else hand_participants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hand_participants_all": hand_participants_all},
    }
    return res


async def get_hand_participants_id(db: Session, id: int):

    query = db.query(models.HandParticipants)
    query = query.filter(and_(models.HandParticipants.id == id))

    hand_participants_one = query.first()

    hand_participants_one = (
        (
            hand_participants_one.to_dict()
            if hasattr(hand_participants_one, "to_dict")
            else vars(hand_participants_one)
        )
        if hand_participants_one
        else hand_participants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hand_participants_one": hand_participants_one},
    }
    return res


async def put_hand_participants_id(
    db: Session, raw_data: schemas.PutHandParticipantsId
):
    id: int = raw_data.id
    hand_id: int = raw_data.hand_id
    player_id: int = raw_data.player_id

    query = db.query(models.HandParticipants)
    query = query.filter(and_(models.HandParticipants.id == id))
    hand_participants_edited_record = query.first()

    if hand_participants_edited_record:
        for key, value in {
            "id": id,
            "hand_id": hand_id,
            "player_id": player_id,
        }.items():
            setattr(hand_participants_edited_record, key, value)

        db.commit()
        db.refresh(hand_participants_edited_record)

        hand_participants_edited_record = (
            hand_participants_edited_record.to_dict()
            if hasattr(hand_participants_edited_record, "to_dict")
            else vars(hand_participants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hand_participants_edited_record": hand_participants_edited_record},
    }
    return res


async def delete_hand_participants_id(db: Session, id: int):

    query = db.query(models.HandParticipants)
    query = query.filter(and_(models.HandParticipants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        hand_participants_deleted = record_to_delete.to_dict()
    else:
        hand_participants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"hand_participants_deleted": hand_participants_deleted},
    }
    return res
