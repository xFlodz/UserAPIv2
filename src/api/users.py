from fastapi import APIRouter, Depends, status

from src.core.dependencies import get_user_service
from src.schemas.user import UserRegisterRequest, UserRegisterResponse
from src.services.user import UserService

router = APIRouter()

@router.get('/')
def health_status():
    ...

@router.post('/create', response_model=UserRegisterResponse, status_code=status.HTTP_201_CREATED)
async def create_user(data: UserRegisterRequest,
                      service: UserService = Depends(get_user_service)
                      ) -> UserRegisterResponse:
    try:
        user = await service.register(data)
        return UserRegisterResponse.model_validate(user)
    except Exception as e:
        raise e

