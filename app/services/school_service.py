from typing import Any, Dict, List

from fastapi import HTTPException, status
from dependency_injector.wiring import inject, Provide
import structlog

from app.schemas.school_schema import (
    SchoolCreate,
    SchoolUpdate,
    School as SchoolSchema,
)

logger = structlog.get_logger(__name__)


class SchoolService:
    @inject
    def __init__(
        self,
        school_repository = Provide["school_repository"],
        prometheus = Provide["prometheus"],
    ):
        self.school_repository = school_repository
        self.prometheus = prometheus

    async def create_school(self, data: SchoolCreate) -> SchoolSchema:
        try:
            logger.info("SchoolService: Creating school...")

            # Ensure name is unique
            existing = await self.school_repository.find_by_name(data.name)
            if existing:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="School name already exists",
                )

            school = await self.school_repository.create(data.model_dump())

            # Record business event (best-effort)
            try:
                self.prometheus.record_business_event(
                    "school_created",
                    "success",
                )
            except Exception:
                logger.warning(
                    "SchoolService: Failed to record Prometheus event",
                    exc_info=True,
                )

            logger.info(
                "SchoolService: School created successfully",
                school_id=str(school.id),
            )
            return school
        except Exception:
            logger.error(
                "SchoolService: Failed to create school.",
                exc_info=True,
            )
            raise

    async def get_school(self, school_id: Any) -> SchoolSchema:
        try:
            logger.info(
                "SchoolService: Getting school...",
                school_id=str(school_id),
            )
            school = await self.school_repository.findById(school_id)
            if not school:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="School not found",
                )
            return school
        except Exception:
            logger.error(
                "SchoolService: Failed to get school.",
                exc_info=True,
            )
            raise

    async def list_schools(self) -> List[SchoolSchema]:
        try:
            logger.info("SchoolService: Listing schools...")
            schools = await self.school_repository.findAll()
            return schools
        except Exception:
            logger.error(
                "SchoolService: Failed to list schools.",
                exc_info=True,
            )
            raise

    async def update_school(
        self,
        school_id: Any,
        data: SchoolUpdate,
    ) -> SchoolSchema:
        try:
            logger.info(
                "SchoolService: Updating school...",
                school_id=str(school_id),
            )

            update_data: Dict[str, Any] = (
                data.model_dump(exclude_unset=True)
            )
            if not update_data:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="No fields provided for update",
                )

            school = await self.school_repository.update(
                school_id,
                update_data,
            )
            if not school:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="School not found",
                )

            logger.info(
                "SchoolService: School updated successfully",
                school_id=str(school_id),
            )
            return school
        except Exception:
            logger.error(
                "SchoolService: Failed to update school.",
                exc_info=True,
            )
            raise

    async def delete_school(self, school_id: Any) -> None:
        try:
            logger.info(
                "SchoolService: Deleting school...",
                school_id=str(school_id),
            )
            deleted = await self.school_repository.delete(school_id)
            if not deleted:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="School not found",
                )
            logger.info(
                "SchoolService: School deleted successfully",
                school_id=str(school_id),
            )
        except Exception:
            logger.error(
                "SchoolService: Failed to delete school.",
                exc_info=True,
            )
            raise