"""
Employee entity — ORM mapped class for table `employees`.
"""
import enum



from sqlalchemy import Enum






from datetime import datetime
from typing import Any

from alembic import op
from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship



from models.entity import Entity

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.address import Address
    from models.department import Department

class EmployeeRole(enum.Enum):
    UI="UI"
    UX="UX" 
    HR="HR"
    DEVELOPER="DEVELOPER"


relationship("Address")
relationship("Department")

from models.department import employee_department



def _datetime_to_iso(value: datetime | None) -> str | None:
    if value is None:
        return None
    return value.isoformat()


class Employee(Entity):
    __abstract__=False
    __tablename__ = "employees"


    name: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(Integer,nullable=True)
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    password_hash: Mapped[str]=mapped_column(String(255), nullable=False)

    addresses: Mapped[list["Address"]]=relationship("Address",back_populates="employee")
    # departments: Mapped[list["Department"]]=relationship("Departments", back_populates="department")

    from models.department import Department, employee_department

    from models.department import Department, employee_department

    from models.department import Department, employee_department

    departments: Mapped[list["Department"]] = relationship(
        "Department",
        secondary=employee_department,
        back_populates="employees"


    
    )
    role:Mapped[EmployeeRole]=mapped_column(Enum(EmployeeRole, name="employeerole",values_callable=lambda enum_cls: [e.value for e in enum_cls]), nullable=False, server_default=EmployeeRole.DEVELOPER.value )



















    # def to_api_dict(self) -> dict[str, Any]:
    #     """JSON-friendly representation (ISO 8601 for timestamps)."""
    #     return {
    #         "id": self.id,
    #         "name": self.name,
    #         "email": self.email,
    #         "created_at": _datetime_to_iso(self.created_at),
    #         "updated_at": _datetime_to_iso(self.updated_at),
    #         "deleted_at": _datetime_to_iso(self.deleted_at),
    #     }
    

# class Address(Entity):
#     __abstract__= False
#     __tablename__="address"

#     line1: Mapped[str]=mapped_column(String(100), nullable=True)
#     city:Mapped[str]=mapped_column(String(100), nullable=True)
#     postal_code:Mapped[str]=mapped_column(String(100), nullable=True)
#     country:Mapped[str]=mapped_column(String(100), nullable=True)

