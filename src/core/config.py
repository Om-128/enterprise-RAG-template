from dotenv import load_dotenv
from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# LiteLLM reads the API keys from environment variables, so load .env into them
load_dotenv()


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_ignore_empty=True,  # KEY= in .env counts as missing
        hide_input_in_errors=True,  # never print key values in error messages
    )

    # ---------------- API keys (from .env) ----------------
    groq_api_key: SecretStr
    gemini_api_key: SecretStr
    openrouter_api_key: SecretStr | None = None

    # ---------------- LLM ----------------
    generator_model: str = "groq/openai/gpt-oss-120b"
    judge_model: str = "gemini/gemini-3.5-flash-lite"
    llm_temperature: float = 0
    llm_timeout_seconds: int = 60


settings = Settings()
