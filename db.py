import atexit
import datetime
import os

from sqlalchemy import DateTime, Integer, String, create_engine, func
from sqlalchemy.orm import DeclarativeBase, MappedColumn, mapped_column, sessionmaker

POSTGRES_USER = os.environ.get("POSTGRES_USER", "app")
POSTGRES_PASSWORD = os.environ.get("POSTGRES_PASSWORD", "1234")
POSTGRES_DB = os.environ.get("POSTGRES_DB", "app")
POSTGRES_HOST = os.environ.get("POSTGRES_HOST", "127.0.0.1")
POSTGRES_PORT = os.environ.get("POSTGRES_PORT", "5431")

PG_DSN = f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"

engine = create_engine(PG_DSN)
Session = sessionmaker(bind=engine)


class Base(DeclarativeBase):

    @property
    def id_dict(self):
        return {"id": self.id}


class Market(Base):
    __tablename__ = "markets"

    id: MappedColumn[int] = mapped_column(Integer, primary_key=True)
    title: MappedColumn[str] = mapped_column(String, nullable=False)
    description: MappedColumn[str] = mapped_column(String)
    owner: MappedColumn[str] = mapped_column(String, nullable=False)
    posted_time: MappedColumn[datetime.datetime] = mapped_column(
        DateTime, server_default=func.now()
    )

    @property
    def dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "owner": self.owner,
            "posted_time": int(self.posted_time.timestamp()),
        }




Base.metadata.create_all(engine)
atexit.register(engine.dispose)
