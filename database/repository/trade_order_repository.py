from database.connection import SessionLocal

from database.models.trade_order_entity import TradeOrderEntity

from core.enums import OrderStatus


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