
from featurely.repositories.flags_repository import FlagsRepository
from featurely.schemas.flags import FlagCreate


class FlagsService:
    def __init__(self, flag_repo: FlagsRepository):
        self.flag_repo = flag_repo

    async def get_flags(self):
            flag_data = await self.flag_repo.read_all_flags()
            return flag_data

    async def create_flag(self, payload: FlagCreate):
            create_flag = await self.flag_repo.create_flag(payload)
            return create_flag
