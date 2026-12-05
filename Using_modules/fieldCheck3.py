from pydantic import BaseModel, EmailStr, Field

class Test(BaseModel):
    name: str = Field(min_length = 3, max_length = 15)

naam = input("Enter name: ")
o = Test(name = naam)
print(o)