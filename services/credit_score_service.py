import base64
from .credit_scorer.score_engine import CreditScoreEngineModel
from .pdf_generator.generate_pdf import CreditScorePDFGenerator


class CreditScoreServiceConfig:
    def __init__(self):
        self.scorer = CreditScoreEngineModel()
        self.pdf_generator = CreditScorePDFGenerator()


class CreditScoreService:
    def __init__(self):
        self.config = CreditScoreServiceConfig()

    async def calculate_credit_score_and_generate_pdf(self, _phone_number):
        score_result = await self.config.scorer.generate_credit_score(user_phone_number=_phone_number)

        pdf_bytes = self.config.pdf_generator.generate_credit_score_pdf_bytes(_pdf_title=_phone_number, _score_result=score_result)
        pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

        return {
            "score_result": score_result,
            "pdf_report": pdf_base64,
            "filename": f"{_phone_number}_credit_score_report.pdf"
        }


if __name__ == "__main__":
    # Example Usage
    user_phone_number = "953-582-7072"  # This variable comes from the frontend
    credit_score = CreditScoreService()
    json_result = credit_score.calculate_credit_score_and_generate_pdf(_phone_number=user_phone_number)
    print(json_result)