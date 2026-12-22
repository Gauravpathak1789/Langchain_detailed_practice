from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Person(BaseModel):
    name: str
    age: int
    email:Optional[EmailStr]= None
    cgpa:float=Field(gt=0,lt=10,description="CGPA should be between 0 and 10",default=5.0)

new_person=Person(name='John Doe',age=30,email='john.doe@example.com',)
print(new_person)