from sqlalchemy import Column, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Earthquake(Base):
    __tablename__ = 'earthquakes'

    id = Column(String, primary_key=True)
    magnitude = Column(Float)
    place = Column(String)
    time = Column(DateTime)
    longitude = Column(Float)
    latitude = Column(Float)
