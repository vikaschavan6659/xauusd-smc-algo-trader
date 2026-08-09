from app.database.connection import SessionLocal

from app.database.models.trade_order_entity import TradeOrderEntity

from app.core.enums import OrderStatus


class TradeOrderRepository:

    @staticmethod
    def save(signal_id, trade_order):

        session = SessionLocal()

        try:

            entity = TradeOrderEntity(

                signal_id=signal_id,

                order_name=trade_order.order_name,

                symbol=trade_order.symbol,

                direction=trade_order.direction,

                entry_price=trade_order.entry_price,

                stop_loss=trade_order.stop_loss,

                take_profit=trade_order.take_profit,

                lot_size=trade_order.lot_size,

                status=OrderStatus.PENDING.value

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

    @staticmethod
    def update_mt5_order(order_id, mt5_order_id):

        session = SessionLocal()

        try:

            entity = session.get(TradeOrderEntity, order_id)

            if entity is None:
                return

            entity.mt5_order_id = mt5_order_id

            session.commit()

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()

    @staticmethod
    def update_status(order_id, status):

        session = SessionLocal()

        try:

            entity = session.get(TradeOrderEntity, order_id)

            if entity is None:
                return

            entity.status = status

            session.commit()

        except Exception:
            session.rollback()
            raise

        finally:
            session.close()

    @staticmethod
    def find_pending():

        session = SessionLocal()

        try:

            return (
                session.query(TradeOrderEntity)
                .filter(
                    TradeOrderEntity.status == "PENDING"
                )
                .all()
            )

        finally:
            session.close()