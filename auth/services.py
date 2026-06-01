from models import Employee, employee
from exceptions import UnauthorizedException
from sqlalchemy.ext.asyncio import AsyncSession
from auth.utils import create_refresh_token, verify_password, create_access_token,decode_access_token
from employees import repo

async def login(db : AsyncSession, email: str, password: str)->Employee | None:
    employee = await repo.get_by_email(db, email)
    if employee is None:
        raise UnauthorizedException("Invalid email or password")
    if not verify_password(password,employee.password_hash):
        raise UnauthorizedException("Invalid email or password")
    access_token = create_access_token({"id": employee.id,"email": employee.email})
    refresh_token = create_refresh_token({"id": employee.id,"email": employee.email})


    return {"access_token": access_token,"refresh_token": refresh_token}




def refresh_access_token(
    refresh_token: str
):
    payload = decode_access_token(
        refresh_token
    )

    if payload is None:
        raise UnauthorizedException(
            "Invalid refresh token"
        )

    if payload.get("type") != "refresh":
        raise UnauthorizedException(
            "Invalid refresh token"
        )

    access_token = create_access_token(
        {
            "id": payload["id"],
            "email": payload["email"]
        }
    )

    return {
        "access_token": access_token
    }




async def login(db: AsyncSession, email: str, password: str):
    employee = await repo.get_by_email(db, email)
    if employee is None:
        raise UnauthorizedException("Invalid email or password")
    if not verify_password(password, employee.password_hash):
        raise UnauthorizedException("Invalid email or password")
    token = create_access_token({
        "id":employee.id,
        "email":employee.email,
        "role":employee.role.value,
    })
    return token