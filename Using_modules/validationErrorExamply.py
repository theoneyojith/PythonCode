from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id : int
    name : str
    is_active: bool = True

user = User(id = "101", name = "JohnDoe") #speciality of pydantic, converts string input into integer if the value is an integer inside the double quotes, instead of giving error
print(user.id)
print(user.is_active)

try:
    User(id="abc", name="Yojith") #error because id here is a string, put integer and no error will come

except ValidationError as e:
    print(e)