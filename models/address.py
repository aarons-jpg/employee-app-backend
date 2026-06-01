from datetime import datetime
from typing import Any, Optional

from sqlalchemy import DateTime, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship


from models.employee import Employee
from models.entity import Entity







class Address(Entity):
    __abstract__= False
    __tablename__="addresses"

    employee_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("employees.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    line1: Mapped[str]=mapped_column(String(100), nullable=True)
    city:Mapped[str]=mapped_column(String(100), nullable=True)
    postal_code:Mapped[str]=mapped_column(String(100), nullable=True)
    country:Mapped[str]=mapped_column(String(100), nullable=True)

    employee: Mapped["Employee"] = relationship(
    "Employee",
    back_populates="addresses"
    )