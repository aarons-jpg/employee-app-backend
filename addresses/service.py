from sqlalchemy.ext.asyncio import AsyncSession

from employees import repo as employee_repo
from addresses import repo as address_repo
from exceptions import NotFoundException
from addresses.schemas import AddressCreate
from addresses.schemas import AddressUpdate


async def create_address(
    db: AsyncSession,
    body: AddressCreate,
):
    employee = await employee_repo.employee_finder(
        body.employee_id,
        db,
    )

    if employee is None:
        raise NotFoundException(
            "Employee not found"
        )

    return await address_repo.create(
        db=db,
        employee_id=body.employee_id,
        line1=body.line1.strip(),
        city=body.city.strip(),
        postal_code=body.postal_code.strip(),
        country=body.country.strip(),
    )







async def get_address_by_id(
    address_id: int,
    db: AsyncSession
):
    address = await address_repo.get_by_id(
        db,
        address_id
    )

    if address is None:
        raise NotFoundException(
            "Address not found"
        )

    return address








async def update_address(
    address_id: int,
    body: AddressUpdate,
    db: AsyncSession
):
    address = await address_repo.get_by_id(
        db,
        address_id
    )

    if address is None:
        raise NotFoundException(
            "Address not found"
        )

    return await address_repo.update_address(
        address,
        body,
        db
    )






async def delete_address(
    address_id: int,
    db: AsyncSession
):
    address = await address_repo.get_by_id(
        db,
        address_id
    )

    if address is None:
        raise NotFoundException(
            "Address not found"
        )

    return await address_repo.delete_address(
        address,
        db
    )





async def delete_employee_address(
    employee_id: int,
    address_id: int,
    db: AsyncSession
):
    address = await address_repo.get_by_id(
        db,
        address_id
    )

    if address is None:
        raise NotFoundException(
            "Address not found"
        )

    if address.employee_id != employee_id:
        raise NotFoundException(
            "Address does not belong to employee"
        )

    return await address_repo.delete_address(
        address,
        db
    )