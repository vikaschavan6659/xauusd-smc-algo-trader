from app.database.connection import engine
from app.database.database import Base

# Import all entities here
from app.database.models.trade_signal_entity import TradeSignalEntity


def create_tables():

    Base.metadata.create_all(bind=engine)

    print("✅ Database Tables Created")