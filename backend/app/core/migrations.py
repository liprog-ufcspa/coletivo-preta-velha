import os
from pathlib import Path

from alembic import command
from alembic.config import Config


def upgrade_database() -> None:
    config_path = Path(__file__).resolve().parents[2] / "alembic.ini"
    config = Config(str(config_path))
    database_url = os.getenv("DATABASE_URL", "postgresql+psycopg://localhost/coletivo")
    config.set_main_option("sqlalchemy.url", database_url.replace("%", "%%"))
    command.upgrade(config, "head")
