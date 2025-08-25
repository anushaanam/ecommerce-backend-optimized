from repository.category_repo import categoryrepo

class CategoryService():
    def addcategory(self,category,db):
        return categoryrepo.addcategory(category,db)
    
   
    def getproduct(self,categoryname,db):
        products = categoryrepo.getproduct(categoryname,db)
        return products

    
    def getcategoryid(self,categoryname:str,db):
        return categoryrepo.getcategoryid(categoryname,db)
    def getallcategories(self,db):
        return categoryrepo.getallcategories(db)
    def filterbyprice(self,startprice,endprice,categoryname,db):
        return categoryrepo.filterbyprice(startprice,endprice,categoryname,db)
    def getsubcategories(self,categoryname,db):
        return categoryrepo.getsubcategories(categoryname,db)
    def getallproducts(self,categoryname,db):
        return categoryrepo.getallproducts(categoryname,db)
    
    def getfilteredproducts(self,certificatenames,subcategoryname,db):
        return categoryrepo.getfilteredproducts(certificatenames,subcategoryname,db)
    


    def getalldata(self,db):
        return categoryrepo.getalldata(db)
    def mainrequest(self,category,minprice,maxprice,certificate,db):
       return categoryrepo.mainrequest(category,minprice,maxprice,certificate,db)
    




    def pagination(self,keyword,category,minprice,maxprice,certificate,pageno,limit,db):
       return categoryrepo.pagination(keyword,category,minprice,maxprice,certificate,pageno,limit,db)
   
   
    

categoryservice = CategoryService()
