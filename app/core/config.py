from __future__ import annotations
from dataclasses import dataclass
from os import getenv

@dataclass(frozen=True)
class Config:
    ENV: str
    FRONTEND_URL: str
    CORS_ORIGINS: list[str]

    @staticmethod
    def load() -> "Config":
        frontend_url = getenv("FRONTEND_URL", "http://localhost:3000")

        return Config(
            ENV=getenv("ENV", "development"),
            FRONTEND_URL=frontend_url,
            CORS_ORIGINS=[frontend_url],
        )

config = Config.load()
