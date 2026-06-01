from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from fastapi import Depends, FastAPI, HTTPException, status, Body, Response,Request
from fastapi import FastAPI, status, HTTPException, Body, Depends
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import IntegrityError
from config import settings
from exceptions.handlers import register_exception_handlers
from models import Employee
from dataclasses import dataclass
from datetime import datetime
from typing import TypedDict
import logging
import time
from employees.router import router as employee_router
from exceptions import NotFoundException
from auth.router import router as auth_router 
from middleware.logger import RequestLoggingMiddleware
from middleware.__init__ import configure_middleware
from addresses.router import router as address_router
from departments.router import (router as department_router)




logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)





@asynccontextmanager
async def lifespan(app: FastAPI):
    yield

app = FastAPI(
    title="Employee App",
    description="Simple Employee App",
    version="1.0.0",
    lifespan=lifespan
)

configure_middleware(app)
register_exception_handlers(app)


@app.exception_handler(NotFoundException)
async def value_error_handler(request:Request, exc:NotFoundException):
    return JSONResponse(
        status_code=400,
        content={"detail":str(exc)}
    )


# app.add_middleware(RequestLoggingMiddleware)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=False,
#     allow_methods=["*"],
#     allow_headers=["*"],
#     expose_headers=["X-Process-Time"],
# )

# configure_middleware(app)

app.include_router(employee_router)
app.include_router(auth_router)
app.include_router(address_router)
app.include_router(department_router)


# @dataclass
# class EmployeeCreate:
#     first_name: str
#     last_name: str


# class EmployeeResponse(TypedDict):
#     id: int
#     first_name: str
#     last_name: str
#     is_deleted: bool


# _employees: dict[int, dict] = {}
# _next_id: int = 1


# @app.post("/employee", status_code=status.HTTP_201_CREATED, tags=["Employees"])
# async def create_employee(body: dict = Body(...), db: AsyncSession = Depends(get_db)):
#     name = body.get("name")
#     email = body.get("email")
#     if not isinstance(name, str) or not name.strip():
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="name must be a non-empty string")
#     if not isinstance(email, str) or not email.strip():
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="email must be a non-empty string")
#     db_employee = Employee(name=name.strip(), email=email.strip())
#     db.add(db_employee)
#     try:
#         await db.commit()
#     except IntegrityError:
#         await db.rollback()
#         raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Email '{email.strip()}' is already in use")
#     await db.refresh(db_employee)
#     return db_employee.to_api_dict()



# @app.get("/employee", tags=["Employees"])
# async def get_all_employees(db: AsyncSession = Depends(get_db)):
#     stmt = select(Employee).where(Employee.deleted_at.is_(None))
#     result = await db.scalars(stmt)
#     return [r.to_api_dict() for r in result.all()]

# @app.get(
#     "/employees/{employee_id}",
#     tags=["Employees"]
# )
# async def get_employee_by_id(
#     employee_id: int,
#     db: AsyncSession = Depends(get_db)
# ):
#     stmt = select(Employee).where(
#         Employee.id == employee_id,
#         Employee.deleted_at.is_(None)
#     )

#     result = await db.scalars(stmt)
#     employee = result.first()

#     if employee is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Employee not found"
#         )

#     return employee.to_api_dict()

"""111!!"""

# @app.put(
#     "/employees/{employee_id}",
#     tags=["Employees"]
# )
# async def update_employee(
#     employee_id: int,
#     body: dict = Body(...),
#     db: AsyncSession = Depends(get_db)
# ):
#     stmt = select(Employee).where(
#         Employee.id == employee_id,
#         Employee.deleted_at.is_(None)
#     )

#     result = await db.scalars(stmt)
#     employee = result.first()

#     if employee is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Employee not found"
#         )

#     name = body.get("name")
#     email = body.get("email")

#     if not isinstance(name, str) or not name.strip():
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="name must be a non-empty string"
#         )

#     if not isinstance(email, str) or not email.strip():
#         raise HTTPException(
#             status_code=status.HTTP_400_BAD_REQUEST,
#             detail="email must be a non-empty string"
#         )

#     employee.name = name.strip()
#     employee.email = email.strip()

#     try:
#         await db.commit()
#     except IntegrityError:
#         await db.rollback()
#         raise HTTPException(
#             status_code=status.HTTP_409_CONFLICT,
#             detail=f"Email '{email.strip()}' is already in use"
#         )

#     await db.refresh(employee)

#     return employee.to_api_dict()


# @app.delete(
#     "/employees/{employee_id}",
#     status_code=status.HTTP_200_OK,
#     tags=["Employees"]
# )
# async def soft_delete_employee(
#     employee_id: int,
#     db: AsyncSession = Depends(get_db)
# ):
#     stmt = select(Employee).where(
#         Employee.id == employee_id,
#         Employee.deleted_at.is_(None)
#     )

#     result = await db.scalars(stmt)
#     employee = result.first()

#     if employee is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Employee not found"
#         )
#     employee.deleted_at = datetime.now()
#     employee.updated_at

#     await db.commit()

#     return {
#         "message": "Employee soft deleted"
#     }




@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "env": settings.app_env, "debug": settings.debug}