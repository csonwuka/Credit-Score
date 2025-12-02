from sqlalchemy import Column, String, Float, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.declarative import declarative_base
import uuid
from loguru import logger

Base = declarative_base()

try:
    class UserBehavior(Base):
        __tablename__ = "user_behavior"

        id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
        full_name = Column(String)
        phone_number = Column(String)

        # Mobile Money Patterns
        momo_balance = Column(Float) # account balance. Higher is better
        momo_avg_monthly_inflow = Column(Float) # avg monthly income
        momo_avg_monthly_outflow = Column(Float) # avg monthly expenses.
        momo_avg_monthly_transaction_count = Column(Integer) # avg monthly number of transactions. Higher is better
        momo_savings_ratio = Column(Float) # savings ratio. Higher is better

        # Utility Payment History
        total_electricity_payments_last_6mo = Column(Integer) # sum of electricity bills paid in the last 6 months. Higher is better
        total_waste_bill_payments_last_6mo = Column(Integer) # sum of waste bills paid in the last 6 months. Higher is better

        # Airtime Purchase Frequency
        avg_monthly_airtime_top_up = Column(Integer) # avg amount of airtime top up made monthly. Higher is better
        avg_monthly_mobile_data_usage_gb = Column(Integer) # avg amount of data (in gb) used monthly. Higher is better

        # Sim Stability Check
        current_sim_use_duration_mt = Column(Integer) # the number of months current sim has been in use. Higher is better
        sim_swap_freq = Column(Integer) # the amount of times sim card has been changed. Lower is better
        sim_network_trust_score = Column(Integer) # the trust score (1 - 10) provided by 3rd party contact network. Higher is better

        # Existing debt check
        transfer_to_loan_app = Column(Integer) # Does this person make transfers to loan apps. 0 for no, 1 for yes. Lower is better

        # Employment Check
        employment_status = Column(Integer) # Is this person employed. 0 for no, 1 for yes. Higher is better

        # App Usage Category
        app_usage_category = Column(Integer) # A number mapping metric. Which app does the person use more often: 0 for Savings, 1 for Finance or 2 for Gambling apps. Lower is better

    logger.success("Created user behavior schema successfully")

except Exception as e:
    logger.error(f"Error creating schema model: {e}")
    raise
