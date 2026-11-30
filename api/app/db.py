import os

from sqlalchemy import create_engine

legacy_engine = create_engine(os.environ["LEGACY_DB_URL"], pool_pre_ping=True)
zent_engine = create_engine(os.environ["ZENT_DB_URL"], pool_pre_ping=True)
