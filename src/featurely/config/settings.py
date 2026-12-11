from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

_THIS_FILE = Path(__file__).resolve()
_PACKAGE_DIR = _THIS_FILE.parent.parent  # src/featurely/
_PROJECT_ROOT = _THIS_FILE.parents[3]  # repo root


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        # Later files take precedence; env vars override both. The package
        # .env is the current location, the repo-root .env is the canonical
        # location going forward. Anchored to __file__, not the CWD, so
        # either works no matter where the app is launched from.
        env_file=(_PACKAGE_DIR / ".env", _PROJECT_ROOT / ".env"),
        extra="forbid",
        env_file_encoding="utf-8",
    )

    DATABASE_URL: str


@lru_cache
def get_settings() -> Settings:
    return Settings()


def __getattr__(name: str) -> Settings:
    # Backwards-compatible lazy alias: `from ... import settings` still
    # works, but nothing is instantiated until it is actually accessed.
    if name == "settings":
        return get_settings()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
