from typing import Dict, List ,Annotated
from fastapi import APIRouter,Depends,HTTPException,Query
from dbsession import dbsession
from sqlalchemy.orm import Session
from schemas.category_schema import AddCategory,Returned,Getallproducts
from services.category_service import categoryservice
from fastapi.exception_handlers import (
    http_exception_handler,
    request_validation_exception_handler,
)
from fastapi.exceptions import RequestValidationError
router = APIRouter()


def getcategoryid(categoryname:str,db):
    return categoryservice.getcategoryid(categoryname,db)


@router.post("/addcategory/")
def addcategory(addcategory:AddCategory , db:Session = Depends(dbsession.get_db)):
    return  categoryservice.addcategory(addcategory,db)

@router.get("/getallcategories")
def getallcategories(db:Session = Depends(dbsession.get_db)):
    return categoryservice.getallcategories(db)

@router.get("/getsubcategories")
def getsubcategories(categoryname:str |None = None,db:Session = Depends(dbsession.get_db)):
    return categoryservice.getsubcategories(categoryname,db)
    



@router.get("/productsofthiscategory/",response_model= List[Returned])
def productsofthiscategory(categoryname:str,db:Session = Depends(dbsession.get_db)):
    #####this is categoryid 
    products = categoryservice.getproduct(categoryname,db)
    return products

@router.get("/filtercategorybyprice",response_model=List[Returned])
def filterbyprice(startprice:int,endprice:int,categoryname:str,db:Session=Depends(dbsession.get_db)):
    products = categoryservice.filterbyprice(startprice,endprice,categoryname,db)
    return products

@router.get("/getallproducts",response_model = List[Returned])
def getallproducts(categoryname:str,db:Session = Depends(dbsession.get_db)):
    products = categoryservice.getallproducts(categoryname,db)
    return products

@router.get("/filteredproducts")
def getfilteredproducts(certificatenames:Annotated[list[str] |None,Query()],subcategory_name:str,db:Session = Depends(dbsession.get_db)): 

    return categoryservice.getfilteredproducts(certificatenames,subcategory_name,db)












@router.get("/getdata/")
def getalldata(db:Session = Depends(dbsession.get_db)):
    return categoryservice.getalldata(db)

@router.get("/mainrequest/")
def mainrequest1(category:str |None=None,minprice:int |None=None,maxprice:int | None=None ,certificate:str |None = None, db:Session=Depends(dbsession.get_db)):
        products= categoryservice.mainrequest(category,minprice,maxprice,certificate,db)
        return products




@router.get("/pagination/" ,response_model= List[Getallproducts])
def mainrequest(keyword:str|None=None,category:str| None=None ,minprice:int |None=None, maxprice:int | None = None ,certificate:str |None = None,pageno:int =1,limit:int = 2,
                 db:Session=Depends(dbsession.get_db)):
        print(keyword)
        try:
           # if  keyword is None:
                 
             #    raise HTTPException(status_code=404,detail= "missing keyword") 
            products= categoryservice.pagination(keyword,category,minprice,maxprice,certificate,pageno,limit,db)
        except:
             raise HTTPException(status_code=400,detail= " Something went wrong!!!!")
       
        return products
