
from typing import Optional
from pydantic import BaseModel


class Basemodelwithorm(BaseModel):
    class config():
        orm_mode =True

class AddCategory(Basemodelwithorm):
    name:str
    parent_id : Optional[int] = None
    
class Returned(Basemodelwithorm):
    id:int
    name:str
    price:float
    image_link:Optional[str] = None
    
class Getallproducts(Basemodelwithorm):
    categoryname:str
    productname:str
    price:int
    certificate:Optional[str] = None
   # totalpages:int
    #totalcount:int