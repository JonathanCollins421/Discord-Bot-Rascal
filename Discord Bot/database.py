
from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///bot.db")

Base = declarative_base()

Session = sessionmaker(bind=engine)

class Fortune(Base):
    __tablename__ = "fortunes"

    id = Column(Integer, primary_key=True)
    content = Column(String, nullable=False)
    associated_user = Column(String, nullable=True)


class WouldYouRather(Base):
    __tablename__ = "would_you_rather"

    id = Column(Integer, primary_key=True)
    content = Column(String, nullable=False)

class Roast(Base):
    __tablename__ = "roasts"

    id = Column(Integer, primary_key=True)
    content = Column(String, nullable=False)
    associated_user = Column(String, nullable=True)

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True)
    username = Column(String, nullable=False)
    streak = Column(Integer, default=0)

    last_message_point = Column(DateTime, nullable=True)
    last_voice_point = Column(DateTime, nullable=True)


