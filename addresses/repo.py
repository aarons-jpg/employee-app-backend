from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.address import Address
from addresses.schemas import AddressUpdate
from datetime import datetime


async def create(
    db: AsyncSession,
    employee_id: int,
    line1: str,
    city: str,
    postal_code: str,
    country: str,
) -> Address:

    address = Address(
        employee_id=employee_id,
        line1=line1,
        city=city,
        postal_code=postal_code,
        country=country,
    )

    db.add(address)

    await db.commit()
    await db.refresh(address)

    return address




async def get_by_id(
    db: AsyncSession,
    address_id: int
) -> Address | None:

    stmt = select(Address).where(
        Address.id == address_id,
        Address.deleted_at.is_(None)
    )

    result = await db.scalars(stmt)

    return result.first()



from datetime import datetime, timezone

async def delete_address(
    address: Address,
    db: AsyncSession
):
    address.deleted_at = datetime.now(
        timezone.utc
    )

    await db.commit()

    return {
        "message": "Address deleted"
    }






async def update_address(
    address: Address,
    body: AddressUpdate,
    db: AsyncSession
) -> Address:

    data = body.model_dump(exclude_unset=True)

    for field, value in data.items():

        if isinstance(value, str):
            value = value.strip()

        setattr(address, field, value)

    await db.commit()
    await db.refresh(address)

    return address







async def delete_address(
    address: Address,
    db: AsyncSession
):
    address.deleted_at = datetime.now()

    await db.commit()

    return {"message": "Address deleted"}