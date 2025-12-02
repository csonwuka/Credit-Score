from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from config.settings import settings


class DBConfig:
    def __init__(self):
        self.DATABASE_URL = settings.DATABASE_URL


class DBInitializer:
    def __init__(self):
        self.config = DBConfig()
        self.engine = None
        self.async_session_factory = None

    def create_engine(self):
        """
        Create and return the async SQLAlchemy engine.
        """
        if not self.engine:
             self.engine = create_async_engine(self.config.DATABASE_URL, echo=True)
        return self.engine

    def create_engine_session(self):
        """
        Return a new async session instance (usable with 'async with').
        """
        if not self.engine:
            self.create_engine()  # ensure engine is initialized first

        if not self.async_session_factory:
            self.async_session_factory = sessionmaker(
                bind=self.engine,
                class_=AsyncSession,
                expire_on_commit=False
            )

        # Return a session instance, not the factory
        return self.async_session_factory()