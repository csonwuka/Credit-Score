import asyncio
from loguru import logger
from sqlalchemy import select
from db.db import DBInitializer
from db.schema_model import UserBehavior


class UserBehaviorFetcherConfig:
    def __init__(self):
        self.db_initializer = DBInitializer()


class UserBehaviorDataFetcher:
    def __init__(self):
        self.config = UserBehaviorFetcherConfig()

    async def fetch_all_records(self):
        try:
            async with self.config.db_initializer.create_engine_session() as session:
                logger.info("Starting to fetch all data from tables...")

                # Fetch all User data
                query = select(UserBehavior).limit(10)
                users = (await session.execute(query)).scalars().all()

                user_info = []
                # Convert SQLAlchemy model instance → dictionary
                for user in users:
                    user_data = {
                        "full_name": user.full_name,
                        "phone_number": user.phone_number
                    }
                    user_info.append(user_data)

                logger.info(f"Fetched {len(user_info)} users.")

                # Display data summary
                logger.success(user_info)
                logger.success("Successfully fetched records!")
                return user_info

        except Exception as err:
            logger.error(f"Error fetching data: {err}")
            raise


    async def fetch_single_record(self, _user_phone_number):
        try:
            async with self.config.db_initializer.create_engine_session() as session:
                logger.info("Starting to fetch data from all tables...")

                # Fetch all User data
                query = select(UserBehavior).where(UserBehavior.phone_number == _user_phone_number)
                user = (await session.execute(query))
                row = user.scalar_one_or_none()

                if row is None:
                    return None

                # Convert SQLAlchemy model instance → dictionary
                user_data = {
                    "full_name": row.full_name,
                    "phone_number": row.phone_number,

                    "momo_balance": row.momo_balance,
                    "momo_avg_monthly_inflow": row.momo_avg_monthly_inflow,
                    "momo_avg_monthly_outflow": row.momo_avg_monthly_outflow,
                    "momo_avg_monthly_transaction_count": row.momo_avg_monthly_transaction_count,
                    "momo_savings_ratio": row.momo_savings_ratio,

                    "total_electricity_payments_last_6mo": row.total_electricity_payments_last_6mo,
                    "total_waste_bill_payments_last_6mo": row.total_waste_bill_payments_last_6mo,

                    "avg_monthly_airtime_top_up": row.avg_monthly_airtime_top_up,
                    "avg_monthly_mobile_data_usage_gb": row.avg_monthly_mobile_data_usage_gb,

                    "current_sim_use_duration_mt": row.current_sim_use_duration_mt,
                    "sim_swap_freq": row.sim_swap_freq,
                    "sim_network_trust_score": row.sim_network_trust_score,

                    "transfer_to_loan_app": row.transfer_to_loan_app,
                    "employment_status": row.employment_status,
                    "app_usage_category": row.app_usage_category
                }
                # logger.info(f"Fetched {len(user)} users.")
                logger.success(f"✅ Successfully fetched user with phone number: {_user_phone_number}")
                return user_data

        except Exception as err:
            logger.error(f"Error fetching data: {err}")
            raise



class UserBehaviorDataViewer:
    def __init__(self):
        self.user_behavior_fetcher = UserBehaviorDataFetcher()

    async def view_all_record(self):
        some_data = await self.user_behavior_fetcher.fetch_all_records()
        return some_data

    async def view_single_record(self, _user_phone_number):
        single_data = await self.user_behavior_fetcher.fetch_single_record(_user_phone_number=_user_phone_number)
        return single_data

if __name__ == "__main__":
    try:
        # Example Usage:
        phone_number = "306-338-6908"  # This is gotten from the frontend, and it must match the backend
        data_viewer = UserBehaviorDataViewer()
        record = asyncio.run(data_viewer.view_single_record(_user_phone_number=phone_number))
        print(record)

    except Exception as e:
        logger.critical(f"Critical failure while running fetch_data.py: {e}")