from app.di.container import container
from dependency_injector.wiring import inject, Provide
from structlog import get_logger

logger = get_logger(__name__)

class SchoolMediator:
    @inject
    def __init__(
        self,
        school_service = Provide["school_service"]
    ):
        self.school_service = school_service

    async def create_school(self, school_data):
        
        try:
            logger.info("SchoolMediator: Creating school...")
            
            user = await self.school_service.create_school(school_data)
            
            logger.info("SchoolMediator: School created successfully.")
            
            return user
        
        except Exception as e:
            logger.error("SchoolMediator: Failed to create school.", exc_info=True)
            raise e

    async def authenticate_user(self, username: str, password: str):
        try:
            logger.info("AuthMediator: Authenticating user...")
            
            result = await self.auth_service.login(username, password)
            
            logger.info("AuthMediator: User authenticated successfully.")
            
            return result
        
        except Exception as e:
            logger.error("AuthMediator: Failed to authenticate user.", exc_info=True)
            raise e
