from fastapi import APIRouter, Depends, Body, status
from sqlalchemy.ext.asyncio import AsyncSession
from addresses.service import delete_employee_address
from auth.dependencies import get_current_user, require_role
from db import get_db 
from employees.service import create, get_all_employee,update_employee,soft_delete_employees
from auth.schemas import TokenPayload
from models.employee import EmployeeRole 
router = APIRouter()

from employees.schemas import EmployeeResponse, EmployeeCreate



# @router.get("/employee/search", tags=["Employee"])
# async def search_employee()

@router.post("/employee", status_code=status.HTTP_201_CREATED, tags=["Employees"],response_model=EmployeeResponse,dependencies=[Depends(require_role(EmployeeRole.HR))])
async def create_employee(body: EmployeeCreate, db: AsyncSession = Depends(get_db)):
    employee= await create(db, body)

    return employee



@router.get("/employee", tags=["Employees"])
async def get_all_employees(db: AsyncSession = Depends(get_db), _current_user:TokenPayload=Depends(get_current_user)):
    employee= await get_all_employee(db)

    return [r for r in employee]




@router.put(
    "/employees/{employee_id}",
    tags=["Employees"],dependencies=[Depends(require_role(EmployeeRole.HR))]
)
async def update_employees(employee_id: int,
    body: dict,
    db: AsyncSession=Depends(get_db) ):
    return await update_employee(employee_id,body, db)



@router.delete("/employee/{employee_id}",tags=["Employees"],dependencies=[Depends(require_role(EmployeeRole.HR))])
async def soft_delete_employee( employee_id: int,db: AsyncSession = Depends(get_db)):
    return soft_delete_employees(employee_id, db)




@router.delete(
    "/employees/{employee_id}/addresses/{address_id}",dependencies=[Depends(require_role(EmployeeRole.HR))]
)
async def delete_employee_address_endpoint(
    employee_id: int,
    address_id: int,
    db: AsyncSession = Depends(get_db)
):
    return await delete_employee_address(
        employee_id,
        address_id,
        db
    )