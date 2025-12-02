from loguru import logger
import os
from langchain_core.prompts import PromptTemplate


class CreditScoreEnginePromptConfig:
    prompt_template_path = os.path.join(
        os.path.dirname(__file__),
        "prompts"
    )


class CreditScoreEnginePromptReader:
    def __init__(self):
        self.config = CreditScoreEnginePromptConfig()

    def read_prompt_template(self, template_name):
        template_path = os.path.join(self.config.prompt_template_path, template_name)
        try:
            with open(template_path, "r", encoding="utf-8") as file:
                prompt_template = file.read()
                logger.info(f"Prompt template '{template_name}' has been read.")
                return prompt_template
        except FileNotFoundError:
            logger.error(f"Prompt template '{template_name}' was not found at the specified path of: {template_path}")
            return ""
        except Exception as e:
            logger.error(f"Error reading prompts template '{template_name}': {e}")


class CreditScoreEnginePromptLoader:
    def __init__(self):
        self.reader = CreditScoreEnginePromptReader()


    def load_prompt_template(self, _template_name):
        template_content = self.reader.read_prompt_template(_template_name)

        if _template_name.startswith("system"):
            return template_content
        elif _template_name.startswith("user"):
            return PromptTemplate(
                template=template_content,
                input_variables=["input_data"],
                template_format="jinja2"
            )
        return None


if __name__ == "__main__":
    # Example usage
    templates = ["system_prompt_template.txt", "user_prompt_template.txt"]
    prompt_loader = CreditScoreEnginePromptLoader()
    prompt = prompt_loader.load_prompt_template(_template_name=templates[0])
    print(prompt)