from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from addresses.service import get_address_by_id
from db.connection import get_db
from addresses.schemas import AddressCreate
from addresses.service import create_address
from addresses.service import delete_address
router = APIRouter()


from addresses.schemas import AddressUpdate
from addresses.service import update_address


@router.post("/addresses",tags=["Address"])
async def create_address_endpoint(
    body: AddressCreate,
    db: AsyncSession = Depends(get_db),
):
    return await create_address(
        db=db,
        body=body,
    )






@router.get("/addresses/{id}",tags=["Address"])
async def get_address(
    address_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await get_address_by_id(
        address_id,
        db
    )








@router.put("/addresses/{address_id}",tags=["Address"])
async def update_address_endpoint(
    address_id: int,
    body: AddressUpdate,
    db: AsyncSession = Depends(get_db)
):
    return await update_address(
        address_id,
        body,
        db
    )






@router.delete("/addresses/{address_id}", tags=["Address"])
async def delete_address_endpoint(
    address_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await delete_address(
        address_id,
        db
    )