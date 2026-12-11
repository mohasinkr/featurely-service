from sqlalchemy import Result, ScalarResult
from featurely.models.flag import Flag
from sqlalchemy.sql import select
from sqlalchemy.ext.asyncio import AsyncSession


class FlagsRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def read_all_flags(self):
        query = select(Flag)
        result = await self.session.scalars(query)
        return result.all()
