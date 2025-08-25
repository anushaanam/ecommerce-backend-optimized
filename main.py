from fastapi import FastAPI
from core.settings import variables


from fastapi.middleware.cors import CORSMiddleware


app =FastAPI(title=variables.Project_Name,version=variables.Project_Version)




origins = [
         "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
   # allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],)
from routes.category_routes import router as category_router
app.include_router(
    category_router
)

from routes.subproduct_routes import router as subproduct_router
app.include_router(
    subproduct_router
)