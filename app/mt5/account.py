import MetaTrader5 as mt5

from app.mt5.models.account_info import AccountInfo


class AccountService:

    @staticmethod
    def get_account_info() -> AccountInfo:

        account = mt5.account_info()

        if account is None:
            raise Exception("Unable to fetch account information.")

        return AccountInfo(
            login=account.login,
            server=account.server,
            balance=account.balance,
            equity=account.equity,
            currency=account.currency,
            leverage=account.leverage
        )