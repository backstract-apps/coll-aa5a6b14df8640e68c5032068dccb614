from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Players(BaseModel):
    name: Optional[str]=None
    balance: Optional[float]=None


class ReadPlayers(BaseModel):
    name: Optional[str]=None
    balance: Optional[float]=None
    class Config:
        from_attributes = True


class MoneyMovements(BaseModel):
    player_id: Optional[int]=None
    amount: Optional[float]=None
    type: Optional[str]=None
    timestamp: Optional[Any]=None


class ReadMoneyMovements(BaseModel):
    player_id: Optional[int]=None
    amount: Optional[float]=None
    type: Optional[str]=None
    timestamp: Optional[Any]=None
    class Config:
        from_attributes = True


class Hands(BaseModel):
    summary: Optional[str]=None
    played_at: Optional[Any]=None


class ReadHands(BaseModel):
    summary: Optional[str]=None
    played_at: Optional[Any]=None
    class Config:
        from_attributes = True


class HandParticipants(BaseModel):
    hand_id: Optional[int]=None
    player_id: Optional[int]=None


class ReadHandParticipants(BaseModel):
    hand_id: Optional[int]=None
    player_id: Optional[int]=None
    class Config:
        from_attributes = True




class PostPlayers(BaseModel):
    name: Optional[str]=None
    balance: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPlayersPlayerId(BaseModel):
    player_id: Optional[int]=None
    name: Optional[str]=None
    balance: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMoneyMovements(BaseModel):
    player_id: Optional[int]=None
    amount: Optional[Any]=None
    type: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutMoneyMovementsMovementId(BaseModel):
    movement_id: Optional[int]=None
    player_id: Optional[int]=None
    amount: Optional[Any]=None
    type: Optional[str]=None
    timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PostHands(BaseModel):
    summary: Optional[str]=None
    played_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostHandParticipants(BaseModel):
    hand_id: Optional[int]=None
    player_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutHandsHandId(BaseModel):
    hand_id: Optional[int]=None
    summary: Optional[str]=None
    played_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutHandParticipantsId(BaseModel):
    id: Optional[int]=None
    hand_id: Optional[int]=None
    player_id: Optional[int]=None

    class Config:
        from_attributes = True

