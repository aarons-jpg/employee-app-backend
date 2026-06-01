from db.connection import get_db
import employees.repo as employee_repo
from fastapi import HTTPException, status,Depends
from sqlalchemy.ext.asyncio import AsyncSession
from models.employee import Employee
from auth.utils import hash_password

from exceptions.__init__ import NotFoundException,BadRequestException


async def  create(db:AsyncSession, body) -> Employee:
    hashed= hash_password(body.password)
    
        # raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="email must be a non-empty string")
    employee= await employee_repo.create(db, body, hashed )
    return employee 




async def get_all_employee(db: AsyncSession):
    employee= await employee_repo.get_all_employees(db)
    return employee


async def update_employee(
    employee_id: int,
    body: dict,
    db: AsyncSession
):
    employee = await employee_repo.employee_finder(
        employee_id,
        db
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return await employee_repo.update_employee(
        employee,
        body,
        db
    )

async def soft_delete_employees(
    employee_id: int,
    db: AsyncSession = Depends(get_db)
):
    employee_get_tockeck = employee_repo.employee_finder(employee_id ,db)
    if employee_get_tockeck is None:
        raise NotFoundException
        # raise HTTPException(
        #     status_code=status.HTTP_404_NOT_FOUND,
        #     detail="Employee not found"
        # )
    else:
        return await employee_repo.soft_delete_employee(employee_id, db)
    



