from fastapi import APIRouter
from loguru import logger
from services.credit_score_service import CreditScoreService
from db.fetch_data import UserBehaviorDataViewer

router = APIRouter()

@router.get("/")
async def view_db_records():
    logger.info("Fetching some data for testing")
    data_viewer = UserBehaviorDataViewer()
    some_db_records = await data_viewer.view_all_record()
    return some_db_records

@router.get("/score_and_generate_pdf/{user_phone_number}")
async def calculate_credit_score(user_phone_number: str):
    # user_phone_number = "953-582-7072"  # This variable comes from the frontend
    credit_score = CreditScoreService()
    json_result = await credit_score.calculate_credit_score_and_generate_pdf(_phone_number=user_phone_number)
    return json_result