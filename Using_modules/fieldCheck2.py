from pydantic import BaseModel, EmailStr, Field

class student_reg(BaseModel):
    name: str = Field(min_length=3, max_length=30)  #Will accept only names of char lenght greater than 3 and less than 30
    age: int = Field(gt=18)                         #Will only accept age value greater than 18
    email: EmailStr

student = student_reg(name = "Yojith", age = 20, email = "lol@gmail.com") 
print(student)