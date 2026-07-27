from database.connection import engine
from database.database import Base

# Import all entities here
from database.models.trade_signal_entity import TradeSignalEntity


def create_tables():

    Base.metadata.create_all(bind=engine)

    print("✅ Database Tables Created")