from fastapi import FastAPI ,Depends,HTTPException
from model import Product
from database import Session,engine
import database_model
from sqlalchemy.orm import Session 
app=FastAPI()
database_model.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Welcome to the Python world!"
products=[
          Product(id=1, name="Laptop", description="Dell XPS 13", price=1000, quantity=5),
          Product(id=2, name="Smartphone", description="Google Pixel 6", price=800, quantity=10),
          Product(id=3, name="Headphones", description="Sony WH-1000XM4", price=350, quantity=15),
            Product(id=4, name="Smartwatch", description="Apple Watch Series 6", price=400, quantity=8),
            Product(id=5, name="Tablet", description="iPad Air", price=600, quantity=12),
            Product(id=6, name="Camera", description="Canon EOS R5", price=3500, quantity=3),
            Product(id=7, name="Monitor", description="LG UltraFine 5K", price=1300, quantity=7),
            Product(id=8, name="Keyboard", description="Logitech MX Keys", price=100, quantity=20),
            Product(id=9, name="Mouse", description="Logitech MX Master 3", price=100, quantity=25),
            Product(id=10, name="Printer", description="HP LaserJet Pro", price=200, quantity=4),
        ]

def get_db():
    db=Session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db=Session()
    count=db.query(database_model.Product).count()
    if count==0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()

init_db()


@app.get("/product")
def get_all_products(db:Session=Depends(get_db)): # type: ignore
    products=db.query(database_model.Product).all()
    return products

@app.get("/product/{id}")
def get_product_by_id(id:int):
    for product in products:
        if product.id==id:
            return product
    return {"error":"Product not found"}

@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return {"message":"Product added successfully"} 

@app.put("/product/{id}")
def update_product(id:int, updated_product:Product):
    for index, product in enumerate(products):
        if product.id==id:
            products[index]=updated_product
            return {"message":"Product updated successfully"}
    return {"error":"Product not found"}

@app.delete("/product/")
def delete_product(id:int):
    for index, product in enumerate(products):
        if product.id==id:
            del products[index]
            return {"message":"Product deleted successfully"}
    return {"error":"Product not found"}


from fastapi.middleware.cors import CORSMiddleware
# ✅ Allow React frontend (port 3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

