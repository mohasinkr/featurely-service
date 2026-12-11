from types import TracebackType
from featurely.config.database import (
    _session_factory,
    get_session_factory,
    get_db_session,
)
from typing import Self
from sqlalchemy.ext.asyncio import AsyncSession


class UnitOfWork:
    def __init__(self):
        self.session: AsyncSession | None = None

    async def __aenter__(self) -> Self:
        self.session = get_session_factory()()
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        assert self.session is not None

        try:
            if exc_type is None:
                await self.session.commit()
            else:
                await self.session.rollback()
        finally:
            await self.session.close()


# class UnitOfWorkFactory:
#     def __init__(self, db_session: AsyncSession):
#         self.db_session = db_session

#     def __call__(self) -> UnitOfWork:
#         return UnitOfWork(self.db_session)
