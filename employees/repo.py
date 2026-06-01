from fastapi import Body, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError 
from db.connection import get_db
from models.address import Address
from models.employee import Employee
from datetime import datetime





async def create(db:AsyncSession,body ,hashed) -> Employee:
    email=body.email
    name=body.name
    role=body.role
    password_hash= hashed
    db_employee = Employee(name=name ,email=email, password_hash=password_hash,role=role)
    db.add(db_employee)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Email '{email.strip()}' is already in use")
    await db.refresh(db_employee)
    return db_employee




async def get_all_employees(db: AsyncSession) -> list[Employee]:
    stmt = select(Employee).where(Employee.deleted_at.is_(None))
    result = await db.scalars(stmt)
    return result.all()




async def get_by_email(db: AsyncSession, email:str) ->Employee:
    stmt = select(Employee).where(Employee.email==email)
    result = await db.scalars(stmt)
    return result.first()





async def employee_finder(
    employee_id: int,
    db: AsyncSession
) -> Employee | None:
    stmt = select(Employee).where(
        Employee.id == employee_id,
        Employee.deleted_at.is_(None)
    )

    result = await db.scalars(stmt)
    employee = result.first()

    return employee


async def update_employee(
    employee: Employee,
    body: dict,
    db: AsyncSession
):
    if body.get("name"):
        employee.name = body["name"].strip()

    if body.get("email"):
        employee.email = body["email"].strip()

    await db.commit()
    await db.refresh(employee)

    return employee



async def soft_delete_employee(
    employee_id: int,
    db: AsyncSession

):
    
    employee = await employee_finder(employee_id, db)
    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
    )
    employee.deleted_at = datetime.now()

    await db.commit()

    return {"message": "employee deleted"}








# async def  create(db, name, email, age):
#     try:
#         await db.commit()
#     except IntegrityError:
#         db.rollback()
#         raise HTTPException(

#             status_code=409,

#             detail=f"Email already in use",

#         )