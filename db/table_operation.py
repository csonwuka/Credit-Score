import asyncio
from loguru import logger
from sqlalchemy import inspect
from db.db import DBInitializer
from db.schema_model import Base


class TableManager:
    """Handles creation and deletion of database tables."""

    def __init__(self):
        self.db_initializer = DBInitializer()

    async def create_tables(self):
        try:
            async with self.db_initializer.create_engine().begin() as conn:
                def check_existing_tables(sync_conn):
                    inspector = inspect(sync_conn)
                    return inspector.get_table_names()

                existing_tables = await conn.run_sync(check_existing_tables)

                if existing_tables:
                    logger.success(f"Tables already exist in the database. Skipping creation.")
                    return

            async with self.db_initializer.create_engine().begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
                logger.success("Tables created successfully!")
        except Exception as err:
            logger.exception(f"Failed to check or create tables: {err}")


    async def drop_tables(self):
        try:
            async with self.db_initializer.create_engine().begin() as conn:
                logger.warning("Dropping all tables...")
                await conn.run_sync(Base.metadata.drop_all)
                logger.success("All tables dropped successfully!")
        except Exception as er:
            logger.exception(f"Failed to drop tables: {er}")


if __name__ == "__main__":
    # Example Code
    try:
        manager = TableManager()
        asyncio.run(manager.drop_tables())
    except Exception as e:
       logger.exception(f"Unexpected error: {e}")