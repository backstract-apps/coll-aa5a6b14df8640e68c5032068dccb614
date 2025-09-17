from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Players(Base):
    __tablename__ = 'players'
    player_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    balance = Column(Float, primary_key=False )


class MoneyMovements(Base):
    __tablename__ = 'money_movements'
    movement_id = Column(Integer, primary_key=True, autoincrement=True )
    player_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    type = Column(String, primary_key=False )
    timestamp = Column(String, primary_key=False )


class Hands(Base):
    __tablename__ = 'hands'
    hand_id = Column(Integer, primary_key=True, autoincrement=True )
    summary = Column(String, primary_key=False )
    played_at = Column(String, primary_key=False )


class HandParticipants(Base):
    __tablename__ = 'hand_participants'
    id = Column(Integer, primary_key=True, autoincrement=True )
    hand_id = Column(Integer, primary_key=False )
    player_id = Column(Integer, primary_key=False )


