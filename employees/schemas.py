from dataclasses import Field

from pydantic import BaseModel, ConfigDict,field_validator


from models.employee import EmployeeRole


class AddressCreate(BaseModel):
    line1:str
    city:str
    postal_code:str
    country:str

    @field_validator("postal_code")
    @classmethod
    def validate_postal_code(cls, v:str) -> str:
        if not v.is_digit():
            raise ValueError("Postal code must contain only digits (0-9)")
        return v 
    # @model_validator(mode="after")

    # # def postal_code_length_for_country(self):
    # #     # country =
    

class EmployeeResponse((BaseModel)):
    model_config=ConfigDict(from_attributes=True)

    id:int
    name:str
    email:str
    age: int|None



class EmployeeCreate(BaseModel):
    model_config= ConfigDict(str_strip_whitespace=True, extra="forbid") 

    name:str
    email:str
    age:int| None=None
    password:str 
    role:EmployeeRole
    address: AddressCreate| None=None


class EmployeeReturnByID(EmployeeResponse):
    model_config= ConfigDict(from_attributes=True)

    # created_at:
    # updated_at:datetime


