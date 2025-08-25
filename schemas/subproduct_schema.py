
from typing import Optional
from pydantic import BaseModel


class Basemodelwithorm(BaseModel):
    class config():
        orm_mode =True


class AddSubproduct(Basemodelwithorm):
    name:str
    product_id:int
    price:float

class Returned(Basemodelwithorm):
    id:int
    name:str
    price:float
    image_link:Optional[str] = None