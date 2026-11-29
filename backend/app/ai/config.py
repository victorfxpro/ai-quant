from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class AIProviderConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    provider_name: str = Field(default="openrouter")
    api_base_url: str = Field(default="https://openrouter.ai/api/v1")
    model_name: str = Field(default="openai/gpt-4.1-mini")
    api_key_env: str = Field(default="OPENROUTER_API_KEY")
