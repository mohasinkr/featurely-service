from sqlalchemy.ext.asyncio import AsyncSession
from featurely.repositories.flags_repository import FlagsRepository
from featurely.repositories.uow import UnitOfWork


class FlagsService:
    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session

    async def get_flags(self):

        async with self.db_session:
            if self.db_session:
                flag_repo = FlagsRepository(self.db_session)
                flag_data = await flag_repo.read_all_flags()
                return flag_data

            return []

    async def insert_flags(self):

        async with self.db_session:
            if self.db_session:
                flag_repo = FlagsRepository(self.db_session)