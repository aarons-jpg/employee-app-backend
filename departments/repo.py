from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from models.department import Department



from models.employee import Employee



async def attach_employee(
    employee: Employee,
    department: Department,
    db: AsyncSession
):
    employee.departments.append(department)

    await db.commit()
    await db.refresh(employee)

    return employee








async def create(
    db: AsyncSession,
    name: str
) -> Department:

    department = Department(
        name=name.strip()
    )

    db.add(department)

    await db.commit()
    await db.refresh(department)

    return department


async def get_all(
    db: AsyncSession
) -> list[Department]:

    stmt = select(Department).where(
        Department.deleted_at.is_(None)
    )

    result = await db.scalars(stmt)

    return result.all()


async def get_by_id(
    db: AsyncSession,
    department_id: int
) -> Department | None:

    stmt = select(Department).where(
        Department.id == department_id,
        Department.deleted_at.is_(None)
    )

    return await db.scalar(stmt)


async def update(
    department: Department,
    data: dict,
    db: AsyncSession
) -> Department:

    for field, value in data.items():

        if isinstance(value, str):
            value = value.strip()

        setattr(department, field, value)

    await db.commit()
    await db.refresh(department)

    return department


async def delete(
    department: Department,
    db: AsyncSession
):

    department.deleted_at = datetime.now(
        timezone.utc
    )

    await db.commit()

    return {
        "message": "Department deleted"
    }


async def detach_employee(
    employee: Employee,
    department: Department,
    db: AsyncSession
):
    employee.departments.remove(
        department
    )

    await db.commit()
    await db.refresh(employee)

    return employee