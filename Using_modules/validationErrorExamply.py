from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id : int
    name : str
    is_active: bool = True

try:
    User(id="abc", name="Yojith") #error because id here is a string, put integer and no error will come

except ValidationError as e:
    print(e)