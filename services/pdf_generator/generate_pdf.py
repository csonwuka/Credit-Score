from io import BytesIO
from reportlab.lib.pagesizes import letter
from ..credit_scorer.score_engine import CreditScoreEngineModel
from reportlab.pdfgen import canvas
import asyncio
import os


class CreditScorePDFGeneratorConfig:
    def __init__(self):
        self.buffer = BytesIO()
        self.pagesize = letter
        self.canvas = canvas.Canvas(self.buffer, pagesize=self.pagesize)


class CreditScorePDFGenerator:
    def __init__(self):
        self.config = CreditScorePDFGeneratorConfig()

    def generate_credit_score_pdf_bytes(self, _pdf_title: str, _score_result: dict) -> bytes:
        self.config.canvas.setFont(psfontname="Helvetica", size=12)
        y = 750
        self.config.canvas.drawString(x=50, y=y, text=f"CREDIT SCORE REPORT FOR {_pdf_title}")
        y -= 40

        for key, value in _score_result.items():
            if isinstance(value, dict):
                self.config.canvas.drawString(50, y, f"{key.capitalize()}:")
                y -= 20
                for sub_key, sub_val in value.items():
                    self.config.canvas.drawString(70, y, f"- {sub_key}: {sub_val}")
                    y -= 20
            else:
                self.config.canvas.drawString(50, y, f"{key.capitalize()}: {value}")
                y -= 20

        self.config.canvas.save()
        self.config.buffer.seek(0)
        return self.config.buffer.read()

    def save_pdf_bytes_to_file(self, _pdf_bytes: bytes, _filepath: str) -> str:
        # Ensure directory exists
        os.makedirs(os.path.dirname(_filepath), exist_ok=True)

        # Save the PDF file
        with open(_filepath, "wb") as f:
            f.write(_pdf_bytes)

        return _filepath


if __name__ == "__main__":
    # Example Usage
    phone_number = "953-582-7072"  # This is gotten from the frontend, and it must match the backend

    scorer = CreditScoreEngineModel()
    result = asyncio.run(scorer.generate_credit_score(user_phone_number=phone_number))
    print("\nFinal LLM Output:\n", result)

    pdf_generator = CreditScorePDFGenerator()
    pdf_bytes = pdf_generator.generate_credit_score_pdf_bytes(_pdf_title=phone_number, _score_result=result)
    # pdf_bytes is returned to the frontend who then converts from bytes back to normal text

    # Save to file
    file_path = f"pdf_reports/{phone_number}_credit_score_report.pdf"
    saved_path = pdf_generator.save_pdf_bytes_to_file(pdf_bytes, file_path)

    print(f"\nPDF saved at: {saved_path}")