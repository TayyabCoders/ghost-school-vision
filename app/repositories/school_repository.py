from typing import Optional, Any

from dependency_injector.wiring import inject, Provide
from structlog import get_logger

from app.repositories.base_repository import BaseRepository
from app.models.school_model import School


logger = get_logger(__name__)


class SchoolRepository(BaseRepository[School]):
    @inject
    def __init__(self, database = Provide["database"], cache: Optional[Any] = Provide["cache"]):
        super().__init__(School, database, cache)

    async def find_by_name(self, name: str) -> Optional[School]:
        try:
            logger.info("SchoolRepository: Finding school by name...")
            school = await self.findOne(filters={"name": name})
            logger.info("SchoolRepository: Found school by name.")
            return school
        except Exception as e:
            logger.error("SchoolRepository: Failed to find school by name.", exc_info=True)
            raise e
