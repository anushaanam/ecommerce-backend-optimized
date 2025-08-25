from sqlalchemy import and_
from dbmodels.subproduct_model import SubProduct
from dbmodels.category_model import Category
 
class SubProductRepo():
    def addsubproduct(self,subproduct,db):
        addedproduct = SubProduct(
            **subproduct.dict()
        )
        db.add(addedproduct)
        db.commit()
        db.refresh(addedproduct)
        return addedproduct
    def getproducts(self,subcategoryname,db):
        subcategoryid = db.query(Category).filter(Category.name == subcategoryname).first()
        return db.query(SubProduct).filter(SubProduct.product_id == subcategoryid.id).all()
    
    def filtersubcategoriesbyprice(self,startprice,endprice,subcategoryname,db):
        categoryid = db.query(Category).filter(Category.name == subcategoryname).first()
       
        result = db.query(SubProduct).filter((SubProduct.product_id == categoryid.id),and_(SubProduct.price>=startprice,SubProduct.price<=endprice)).all()
        for row in result:
            print(row.name)
                
        return result

    
   
    

subproductrepo = SubProductRepo()