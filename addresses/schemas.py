from pydantic import BaseModel


class AddressCreate(BaseModel):
    employee_id: int
    line1: str
    city: str
    postal_code: str
    country: str

from pydantic import BaseModel


class AddressUpdate(BaseModel):
    line1: str | None = None
    city: str | None = None
    postal_code: str | None = None
    country: str | None = None