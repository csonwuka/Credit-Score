import random
from faker import Faker
from db.db import DBInitializer
from db.schema_model import UserBehavior
from loguru import logger


class GenerateDataConfig:
    def __init__(self):
        self.db_initializer = DBInitializer()
        self.faker = Faker()

class GenerateData:
    def __init__(self):
        self.config = GenerateDataConfig()

    def generate_user_record(self):
        # Use the function below or faker naija (then remove faker)
        def generate_phone_number():
            prefixes = ["+234-70", "+234-71", "+234-80", "+234-81", "+234-90", "+234-91"]
            last_eight = "".join(str(random.randint(a=0, b=9)) for _ in range(8))
            prefix = random.choice(prefixes)
            phone_number = prefix + last_eight
            return phone_number

        inflow = random.uniform(a=0, b=30000)
        outflow = random.uniform(inflow * 0.3, inflow * 1.2)

        return UserBehavior(
            full_name = self.config.faker.name(),
            phone_number = generate_phone_number(),

            momo_balance = round(random.uniform(a=0, b=50000), 2), # N0 to N50,000
            momo_avg_monthly_inflow = round(inflow, 2), # N0 to N30,000
            momo_avg_monthly_outflow= round(outflow, 2), # N0 to N36,000
            momo_avg_monthly_transaction_count = random.randint(a=0, b=100), # zero transactions to 100 transactions
            momo_savings_ratio = round(max(0.0, (inflow - outflow) / inflow), 2) if inflow > 0 else 0, # 0 to 0.7

            total_electricity_payments_last_6mo=random.randint(a=0, b=20000), # N0 to N20,000
            total_waste_bill_payments_last_6mo=random.randint(a=0, b=10000), # N0 to N10,000

            avg_monthly_airtime_top_up=random.randint(a=0, b=10000), # N0 to N10,000
            avg_monthly_mobile_data_usage_gb=random.randint(a=0, b=50), # 0 gb to 50gb

            current_sim_use_duration_mt = random.randint(a=0, b=120), # 0 month to 120 months (10 years)
            sim_swap_freq = random.randint(a=0, b=10), # 0 times to 10 times
            sim_network_trust_score = random.randint(a=0, b=10), # trust score: 0 to 10

            transfer_to_loan_app = random.randint(a=0, b=1), # 0 for no, 1 for yes
            employment_status = random.randint(a=0, b=1), # 0 for no, 1 for yes
            app_usage_category = random.randint(a=0, b=2) # 0 for savings apps, 1 for finance apps, 2 for gambling apps
        )


    def generate_mock_data(self, n=100): # generate 100 fake users
        users = [self.generate_user_record() for _ in range(n)]
        return users


if __name__ == "__main__":
    # Example usage:
    try:
        logger.info("Generating fake user data")
        data_generator = GenerateData()
        mock_data = data_generator.generate_mock_data()
        logger.success("Fake user data generated successfully.")
        print(mock_data[:2])
    except Exception as e:
        logger.info(f"Error generating data {e}")

