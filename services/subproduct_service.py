from repository.subproduct_repo import subproductrepo

class SubProductService():
    def addsubproduct(self,subproduct,db):
        return subproductrepo.addsubproduct(subproduct,db)
    def getproducts(self,subcategoryname,db):
        return subproductrepo.getproducts(subcategoryname,db)
    
    def filtersubcategoriesbyprice(self,startprice,endprice,subcategoryname,db):
        products = subproductrepo.filtersubcategoriesbyprice(startprice,endprice,subcategoryname,db)
        return products





subproductservice = SubProductService()