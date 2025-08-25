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
    
    
    def getproduct(self,categoryname,db):
        parent = db.query(Category).filter(Category.name == categoryname).first()
        child = db.query (Category).filter(Category.parent_id == parent.id).all()
        count = 1
        #for row in child:
         #   print(row.name)
        allresults=[]
        for row in child:
            results = db.query(SubProduct).filter(SubProduct.product_id == row.id).all()
            allresults+=results
            
        print(allresults)    
        return allresults
    

    def getcategoryid(self,categoryname:str,db):
        categoryid = db.query(Category).filter(Category.name == categoryname).first()
       
        return categoryid.id
    def getallcategories(self,db):
        return db.query(Category).filter(Category.parent_id == None).all()     
    def filterbyprice(self,startprice,endprice,categoryname,db):
      categoryid = db.query(Category).filter(Category.name == categoryname).first()
      child = db.query (Category).filter(Category.parent_id == categoryid.id).all()
      
      allresults=[]
      for each in child:
          result = db.query(SubProduct).filter((SubProduct.product_id == each.id),and_(SubProduct.price>=startprice,SubProduct.price<=endprice)).all()
          allresults+=result
          for row in result:
              print(row.name,"filteredproduct")
      return allresults

    
      
     
      return categoryid
    def getsubcategories(self,categoryname,db):
        if categoryname:
          categoryid =  db.query(Category).filter(Category.name == categoryname).first()
          return db.query(Category).filter(Category.parent_id == categoryid.id).all()
        else:
            return "Optional"
    
    
    def getallproducts(self,categoryname,db):
        categoryid =  db.query(Category).filter(Category.name == categoryname).first()
        subcategories = db.query(Category).filter(Category.parent_id == categoryid.id).all()
        allresults=[]
        for row in subcategories:
            results = db.query(SubProduct).filter(SubProduct.product_id == row.id).all()
            allresults +=results
        print(allresults)
        return allresults
    
    def getfilteredproducts(self,certificatenames,subcategoryname,db):
        allresults=[]
        results=[]
        productslist=[]
        categoryid =  db.query(Category).filter(Category.name == subcategoryname).first()
        subcategories = db.query(Category).filter(Category.parent_id == categoryid.id).all()
        for row in subcategories:
            products = db.query(SubProduct).filter(SubProduct.product_id == row.id).all()
            allresults +=products
        for row in certificatenames:
         certificateid = db.query(Certificates).filter(Certificates.name == row).first()
         results.append(certificateid)         
         for row in results:
            products = db.query(ProductCertificates).filter(row.id == ProductCertificates.certificate_id).all()
            productslist += products

   


    def getalldata(self,db):
        category1 = aliased(Category)
        category2 = aliased(Category)
        results = db.query(Category.name,category1).join(Category, category1.parent_id == Category.id).all()
        data_dict = defaultdict(list)
        for parent_name, child in results:
          data_dict[parent_name].append(child)
        return dict(data_dict)

       

    def mainrequest(self,category,minprice,maxprice,certificate,db):
       
        
        query = db.query(Category.name,SubProduct.name).join(SubProduct,Category.id == SubProduct.product_id)
      
        if category:
            query = query.filter(or_(Category.parent_id == category,Category.id == category))
        res = query.all()
        for e in res:
            print(e.name)

















       
        
    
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