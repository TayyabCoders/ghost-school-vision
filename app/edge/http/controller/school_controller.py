from app.di.container import container
from dependency_injector.wiring import inject, Provide
from structlog import get_logger

logger = get_logger(__name__)

class SchoolController:
    @inject
    def __init__(self, school_mediator = Provide["school_mediator"]):
        self.school_mediator = school_mediator

    async def create(self, school_data):
        try:
            logger.info("SchoolController: Creating school...")
            
            user = await self.school_mediator.create_school(school_data)
            
            logger.info("SchoolController: School created successfully.")

            return user 

        except Exception as e:
            logger.error("SchoolController: Failed to create school.", exc_info=True)
            raise e

    async def login(self, login_data):
        try:
            logger.info("AuthController: Logging in user...")
            
            user = await self.auth_mediator.authenticate_user(
                login_data.email,
                login_data.password
            )
            
            logger.info("AuthController: User logged in successfully.")
            
            return user

        except Exception as e:
            logger.error("AuthController: Failed to log in user.", exc_info=True)
            raise e
