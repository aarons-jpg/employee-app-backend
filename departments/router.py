from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from db.connection import get_db

from departments.schemas import (
    DepartmentCreate,
    DepartmentUpdate,
)

from departments.service import (
    create_department,
    get_departments,
    get_department,
    update_department,
    delete_department,
    attach_department_to_employee,
    detach_department_from_employee
)

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


@router.post("/")
async def create_department_endpoint(
    body: DepartmentCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_department(
        body,
        db
    )


@router.get("/")
async def get_departments_endpoint(
    db: AsyncSession = Depends(get_db)
):
    return await get_departments(db)


@router.get("/{department_id}")
async def get_department_endpoint(
    department_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await get_department(
        department_id,
        db
    )


@router.put("/{department_id}")
async def update_department_endpoint(
    department_id: int,
    body: DepartmentUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await update_department(
        department_id,
        body,
        db
    )


@router.delete("/{department_id}")
async def delete_department_endpoint(
    department_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await delete_department(
        department_id,
        db
    )




@router.post(
    "/{employee_id}/departments/{department_id}"
)
async def attach_department(
    employee_id: int,
    department_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await attach_department_to_employee(
        employee_id,
        department_id,
        db
    )


@router.delete(
    "/{employee_id}/departments/{department_id}"
)
async def detach_department(
    employee_id: int,
    department_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await detach_department_from_employee(
        employee_id,
        department_id,
        db
    )