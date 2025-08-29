from pydantic import BaseModel,Field

class UserAddRequest(BaseModel):
    name: str = Field(...,min_length=1, max_length=50, examples="Jose")
    email: str = Field(...,min_length=1, max_length=100, examples="example@gmail.com")
    password: str = Field(...,min_length=1, max_length=20, examples="/*^¨Ad23")
    role_id: int = Field(15,gt=0, examples=1)

class UserDelRequest(BaseModel):
    email: str = Field(...,min_length=1, max_length=100, examples="example@gmail.com")

    
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role_id: int