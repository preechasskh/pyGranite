"""Configuration settings for Granite-4.0 WebUI"""

import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""

    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True

    # Model settings
    MODEL_NAME: str = "ibm-granite/granite-4.0-h-1b"
    MODEL_REVISION: str = "main"
    DEVICE: str = "cuda"  # "cuda" or "cpu"
    TORCH_DTYPE: str = "bfloat16"  # "bfloat16", "float16", or "float32"

    # Generation defaults
    DEFAULT_MAX_TOKENS: int = 256  # Reduced for better CPU performance
    DEFAULT_TEMPERATURE: float = 0.7
    DEFAULT_TOP_P: float = 0.9
    DEFAULT_TOP_K: int = 50
    DEFAULT_REPETITION_PENALTY: float = 1.0

    # Context settings
    MAX_CONTEXT_LENGTH: int = 128000

    # Cache settings
    CACHE_DIR: Optional[str] = None

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
