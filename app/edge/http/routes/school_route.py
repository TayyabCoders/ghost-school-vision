from fastapi import APIRouter, Depends
from dependency_injector.wiring import inject, Provide

from app.di.container import container
from app.schemas.school_schema import SchoolCreate, School as SchoolSchema, SchoolCreateResponse
from app.edge.http.controller.school_controller import SchoolController

router = APIRouter()

@router.post("/create", status_code=201, response_model=SchoolCreateResponse)
@inject
async def create_school(
    school_data: SchoolCreate,
    controller: SchoolController = Depends(Provide["school_controller"]),
):
    return await controller.create(school_data)


@router.post("/login", response_model=TokenResponse)
@inject
async def login_user(
    login_data: LoginRequest,
    controller: SchoolController = Depends(Provide["school_controller"]),
):
    return await controller.login(login_data)


@router.post("/refresh", response_model=RefreshTokenResponse)
@inject
async def refresh_token(
    refresh_data: RefreshTokenRequest,
    controller: SchoolController = Depends(Provide["school_controller"]),
):
    """
    Refresh access token using a valid refresh token.
    """
    return await controller.refresh_token(refresh_data)


@router.post("/logout")
@inject
async def logout(
    logout_data: LogoutRequest,
    controller: AuthController = Depends(Provide["auth_controller"]),
):
    """
    Logout user and optionally revoke refresh token.
    """
    return await controller.logout(logout_data)


@router.post("/password-reset/request", response_model=RequestPasswordResetResponse)
@inject
async def request_password_reset(
    request_data: RequestPasswordResetRequest,
    controller: AuthController = Depends(Provide["auth_controller"]),
):
    """
    Request a password reset. Sends a reset token to the user's email.
    """
    return await controller.request_password_reset(request_data)


@router.post("/password-reset/confirm", response_model=ResetPasswordResponse)
@inject
async def reset_password(
    reset_data: ResetPasswordRequest,
    controller: AuthController = Depends(Provide["auth_controller"]),
):
    """
    Reset password using a valid reset token.
    """
    return await controller.reset_password(reset_data)