from pydantic import BaseModel, EmailStr, Field

class Product(BaseModel):
    title: str = Field(min_length = 3, max_length = 50)
    price: float = Field(gt=0 , lt = 100 , description = "Must be greater than zero and less than 100")
    contact_email : EmailStr

item = Product(title = "Laptop", price = 90, contact_email="sales@gmail.com")
print(item)
# gt = 0 means greater than zero
# lt = 100 means less than 100