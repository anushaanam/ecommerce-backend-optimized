from collections import defaultdict
from sqlalchemy import and_, null, or_,Select
from dbmodels.category_model import Category
from dbmodels.subproduct_model import SubProduct
from dbmodels.certificates_model import Certificates
from dbmodels.productcertificates_model import ProductCertificates
from sqlalchemy.orm import aliased 

class CategoryRepo():
    def addcategory(self,category,db):
        newcategory = Category(
            **category.dict()
        )
        db.add(newcategory)
        db.commit()
        db.refresh(newcategory)
        return newcategory
    
    
   




       
        
    
    def pagination(self,keyword,category,minprice,maxprice,certificate,pageno,limit,db):
      
        query = db.query(Category.name.label("categoryname"),SubProduct.name.label("productname"),SubProduct.price.label("price"),SubProduct.certificate.label("certificate")).join(SubProduct,Category.id == SubProduct.product_id)
    
        
        if category:
            query = query.filter(or_(Category.parent_id == category,Category.id == category))
        if keyword:
            search = f"%{keyword}%"
            query = query.filter(Category.name.like(search))

        if minprice:
            query = query.filter(SubProduct.price>=minprice)
        if maxprice:
            query = query.filter(SubProduct.price<=maxprice)
        if certificate:
            query = query.filter(SubProduct.certificate==certificate)
        
        if pageno:
         start = (pageno-1)*limit
    
         end = pageno*limit
  
         result = query.offset(start).limit(limit)
         count = query.count()
         print("Total no of pages : ",count/limit)
         return result
        result = query.all()
       
        return result

      

            
            
           

        

        

            

           

            
        
            


         








            
        

            
        

categoryrepo = CategoryRepo()