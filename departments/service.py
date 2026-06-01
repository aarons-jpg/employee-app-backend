from sqlalchemy.ext.asyncio import AsyncSession

from departments import repo
from departments.schemas import (
    DepartmentCreate,
    DepartmentUpdate,
)
from exceptions import NotFoundException


#
from employees import repo as employee_repo
#



async def attach_department_to_employee(
    employee_id: int,
    department_id: int,
    db: AsyncSession
):
    employee = await employee_repo.employee_finder(
        employee_id,
        db
    )

    if employee is None:
        raise NotFoundException(
            "Employee not found"
        )

    department = await repo.get_by_id(
        db,
        department_id
    )

    if department is None:
        raise NotFoundException(
            "Department not found"
        )

    if department in employee.departments:
        return {
            "message": "Employee already belongs to department"
        }

    return await repo.attach_employee(
        employee,
        department,
        db
    )



async def detach_department_from_employee(
    employee_id: int,
    department_id: int,
    db: AsyncSession
):
    employee = await employee_repo.employee_finder(
        employee_id,
        db
    )

    if employee is None:
        raise NotFoundException(
            "Employee not found"
        )

    department = await repo.get_by_id(
        db,
        department_id
    )

    if department is None:
        raise NotFoundException(
            "Department not found"
        )

    if department not in employee.departments:
        return {
            "message": "Employee is not assigned to department"
        }

    return await repo.detach_employee(
        employee,
        department,
        db
    )






async def create_department(
    body: DepartmentCreate,
    db: AsyncSession
):
    return await repo.create(
        db,
        body.name
    )


async def get_departments(
    db: AsyncSession
):
    return await repo.get_all(db)


async def get_department(
    department_id: int,
    db: AsyncSession
):
    department = await repo.get_by_id(
        db,
        department_id
    )

    if department is None:
        raise NotFoundException(
            "Department not found"
        )

    return department


async def update_department(
    department_id: int,
    body: DepartmentUpdate,
    db: AsyncSession
):
    department = await repo.get_by_id(
        db,
        department_id
    )

    if department is None:
        raise NotFoundException(
            "Department not found"
        )

    data = body.model_dump(
        exclude_unset=True
    )

    return await repo.update(
        department,
        data,
        db
    )


async def delete_department(
    department_id: int,
    db: AsyncSession
):
    department = await repo.get_by_id(
        db,
        department_id
    )

    if department is None:
        raise NotFoundException(
            "Department not found"
        )

    return await repo.delete(
        department,
        db
    )