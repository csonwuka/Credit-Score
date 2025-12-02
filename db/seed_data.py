import asyncio
from loguru import logger
from sqlalchemy import select
from .db import DBInitializer
from .schema_model import UserBehavior
from .table_operation import TableManager
from data.generate_data import GenerateData


class UserSeederConfig:
    def __init__(self):
        self.db_initializer = DBInitializer()


class UserSeeder:
    def __init__(self):
        self.config = UserSeederConfig()
        self.columns = UserBehavior.__table__.columns
        self.manager = TableManager()
        self.data_generator = GenerateData()
        self.data = self.data_generator.generate_mock_data()

    async def insert_users(self):
        async with self.config.db_initializer.create_engine_session() as session:
            logger.info("Checking if database seed is required...")
            await self.manager.create_tables()

            # Check if table already has rows
            existing = await session.execute(select(UserBehavior))
            existing_records = existing.scalars().all()

            if len(existing_records) > 0:
                logger.info(f"Database already seeded with {len(existing_records)} records. Skipping seeding.")
            else:
                logger.info("🔍 Preparing to seed database...")
                try:
                    if not isinstance(self.data, list):
                        raise TypeError("Expected list of users.")
                    session.add_all(self.data)
                    await session.commit()
                    logger.success("Added all user behavior records")
                except Exception as err:
                    await session.rollback()
                    logger.error(f"Error inserting users: {err}")


if __name__ == "__main__":
    # Example Usage
    try:
        logger.info("Starting data seeding pipeline...")
        user_seeder = UserSeeder()
        asyncio.run(user_seeder.insert_users())
        logger.success("Database seeding complete!")
    except Exception as e:
        logger.exception("Unexpected error during seeding: {e}")
        raise