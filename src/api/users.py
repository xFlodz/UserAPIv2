from fastapi import APIRouter

from schemas.user import UserRegisterRequest

router = APIRouter()

@router.get('/')
def status():
    ...

@router.post('/create')
async def create_user(data:UserRegisterRequest):
    ...