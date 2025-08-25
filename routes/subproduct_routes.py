from typing import List
from fastapi import APIRouter,Depends
from dbsession import dbsession
from sqlalchemy.orm import Session

router = APIRouter()
from schemas.subproduct_schema import AddSubproduct,Returned
from services.subproduct_service import subproductservice





@router.post("/addsubproduct/")
def addsubproduct(addsubproduct:AddSubproduct , db: Session  = Depends(dbsession.get_db)):
    return subproductservice.addsubproduct(addsubproduct,db)

@router.get("/getproducts",response_model = List[Returned])
def getproducts(subcategoryname:str,db:Session = Depends(dbsession.get_db)):
    return subproductservice.getproducts(subcategoryname,db)

@router.get("/filtersubcategoriesbyprice",response_model=List[Returned])
def filterbyprice(startprice:int,endprice:int,subcategoryname:str,db:Session=Depends(dbsession.get_db)):
    products = subproductservice.filtersubcategoriesbyprice(startprice,endprice,subcategoryname,db)
    return products
