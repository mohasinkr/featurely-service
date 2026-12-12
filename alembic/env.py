from logging.config import fileConfig

from alembic.ddl.sqlite import SQLiteImpl
from sqlalchemy import engine_from_config, pool

import featurely.models.flag  # noqa: F401  # register Flag in Base.metadata
from alembic import context
from featurely.config.database import Base
from featurely.config.settings import get_settings

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Add your model's MetaData object here for 'autogenerate' support.
# Importing the model modules above registers their tables; models that
# exist but are unused (e.g. models/user.py) are deliberately left out
# until they are completed and actually used.
target_metadata = Base.metadata


_ASYNC_TO_SYNC_DRIVERS = (
    ("sqlite+aiosqlite", "sqlite"),
    ("cloudflare_d1+async", "cloudflare_d1"),
)


class _CloudflareD1Impl(SQLiteImpl):
    # D1 is SQLite-compatible, so its migrations reuse SQLiteImpl's
    # DDL behaviour under the dialect's own registered name.
    __dialect__ = "cloudflare_d1"


def _sync_database_url(url: str) -> str:
    # Migrations below use a sync engine, while the app's DATABASE_URL
    # names an async driver. Map it to the sync driver for the same
    # database (sqlite file, or D1 via its REST API).
    for async_driver, sync_driver in _ASYNC_TO_SYNC_DRIVERS:
        url = url.replace(async_driver, sync_driver, 1)
    return url


# Single source of truth for the DB location is app settings (env var
# or .env), not the sqlalchemy.url placeholder in alembic.ini.
config.set_main_option(
    "sqlalchemy.url", _sync_database_url(get_settings().DATABASE_URL)
)

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        render_as_batch=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            render_as_batch=True,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
