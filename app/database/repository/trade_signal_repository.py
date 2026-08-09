from app.database.connection import SessionLocal
from app.database.models.trade_signal_entity import TradeSignalEntity
from app.strategy.models.trade_signal import TradeSignal


class TradeSignalRepository:

    @staticmethod
    def save(signal: TradeSignal):

        session = SessionLocal()

        try:

            entity = TradeSignalEntity(
                symbol=signal.symbol,
                direction=signal.direction,
                ob_high=signal.ob_high,
                ob_low=signal.ob_low,
                entry_price=signal.entry,
                stop_loss=signal.sl,
                take_profit=signal.tp,
                status="RECEIVED"
            )

            session.add(entity)
            session.commit()
            session.refresh(entity)

            return entity

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()