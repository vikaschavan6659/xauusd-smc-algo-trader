from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config.settings import Settings

password = quote_plus(Settings.DB_PASSWORD)

DATABASE_URL = (
    f"mysql+pymysql://"
    f"{Settings.DB_USERNAME}:{password}"
    f"@{Settings.DB_HOST}:{Settings.DB_PORT}/{Settings.DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)