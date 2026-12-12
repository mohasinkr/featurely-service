from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import select

from featurely.models.flag import Flag
from featurely.schemas.flags import FlagCreate


class FlagsRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def read_all_flags(self):
        query = select(Flag)
        result = await self.session.scalars(query)
        return result.all()

    async def create_flag(self, payload: FlagCreate) -> Flag:
        flag_data = payload.model_dump()
        new_flag = Flag(**flag_data)
        self.session.add(new_flag)
        await self.session.flush()
        await self.session.refresh(new_flag)
        return new_flag
