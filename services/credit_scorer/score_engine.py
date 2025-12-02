from typing import Optional
from loguru import logger
from .prompt_reader import CreditScoreEnginePromptLoader
from config.settings import settings
from langchain_core.prompts import PromptTemplate
from db.fetch_data import UserBehaviorDataViewer
import json
from langchain_openai import ChatOpenAI


class CreditScoreEngineConfig:
    def __init__(self):
        self.openai_api_key = settings.OPENAI_API_KEY
        self.model = settings.OPENAI_MODEL_ID
        self.temperature = settings.OPENAI_TEMPERATURE
        self.max_tokens = settings.OPENAI_MAX_TOKENS
        self.timeout = settings.OPENAI_TIMEOUT


class CreditScoreEngineModel:
    def __init__(self):
        self.config = CreditScoreEngineConfig()
        self.prompt_loader = CreditScoreEnginePromptLoader()
        self.data_viewer = UserBehaviorDataViewer()
        self.llm = None

        if self.config.openai_api_key and ChatOpenAI:
            self.llm = ChatOpenAI(
                api_key=self.config.openai_api_key,
                model=self.config.model,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
                timeout=self.config.timeout
            )
            logger.info("OpenAI client initialized successfully.")
        else:
            logger.warning("No API key provided or OpenAI not installed.")


    def load_prompt_template(self, template_name: Optional[str]) -> PromptTemplate:
        """Load the CV Analyzer prompt template."""
        try:
            logger.info(f"Loading {template_name} template...")
            template_str = self.prompt_loader.load_prompt_template(_template_name=template_name)
            logger.success(f"Prompt template: {template_name} loaded.")
            return template_str

        except Exception as e:
            logger.error(f"Failed to load prompt template: {e}")
            raise

    async def generate_credit_score(self, user_phone_number):
        try:
            user_data = await self.data_viewer.view_single_record(_user_phone_number=user_phone_number)
            user_features = {k: v for k, v in user_data.items() if k not in ["full_name", "phone_number"]}
            templates = ["system_prompt_template.txt", "user_prompt_template.txt"]

            system_prompt = self.load_prompt_template(template_name=templates[0])
            user_template = self.load_prompt_template(template_name=templates[1])
            user_prompt = user_template.format(input_data=user_features)

            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]

            response = self.llm.invoke(messages).content
            logger.success("Credit score evaluated successfully.")

            if isinstance(response, str):
                response = json.loads(response)

            return response

        except Exception as e:
            logger.error(f"Failed to evaluate credit score: {e}")
            return f"Error: {e}"

if __name__ == "__main__":
    # Example Usage
    phone_number = "306-338-6908"  # This is gotten from the frontend, and it must match the backend

    scorer = CreditScoreEngineModel()
    result = scorer.generate_credit_score(user_phone_number=phone_number)
    print("\nFinal LLM Output:\n", result)