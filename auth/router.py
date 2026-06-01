from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from auth import services as auth_service
from auth.schemas import LoginRequest,TokenResponse,RefreshTokenRequest
from db import get_db
from fastapi.security import OAuth2PasswordRequestForm
import logging
import db
logger = logging.getLogger(__name__)

router=APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
async def login(form: OAuth2PasswordRequestForm= Depends(), db:Session=Depends(get_db)):
    token= await auth_service.login(db, form.username, form.password)
    logger.info(f"user{form.user_name} logged in successfully") 
    return TokenResponse(access_token=token["access_token"], token_type="bearer")



# async def login(body:LoginRequest, db:Session=Depends(get_db)):
#     token=await auth_service.login(db,body.email,body.password)
#     return TokenResponse(access_token=token)
    



@router.post("/refresh")
async def refresh(
    body: RefreshTokenRequest
):
    return auth_service.refresh_access_token(
        body.refresh_token
    )



