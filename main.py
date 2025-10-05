from fastapi import FastAPI ,Depends,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from model import Product
from database import Session,engine
import database_model
from sqlalchemy.orm import Session as OrmSession 

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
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
    if db.query(database_model.Product).count() == 0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))
        db.commit()
    db.close()
init_db()

@app.get("/products",response_model=list[Product])
def get_all_products(db:Session=Depends(get_db)): # type: ignore
    products=db.query(database_model.Product).all()
    return products

@app.get("/product/{id}",response_model=Product)
def get_product_by_id(id:int,db:OrmSession=Depends(get_db)): # type: ignore
    product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if not product:
        raise HTTPException(status_code=404,detail="Product not found")
    return product   

@app.post("/products",response_model=Product)
def add_product(product:Product,db:OrmSession=Depends(get_db)): 
    db_product=database_model.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.put("/products/{id}", response_model=Product)
def update_product(id: int, updated_product: Product, db: OrmSession = Depends(get_db)): 
    db_product = db.query(database_model.Product).filter(database_model.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    for key, value in updated_product.model_dump().items():
        setattr(db_product, key, value)
    db.commit()
    db.refresh(db_product)
    return db_product
    # return {"error":"Product not found"}

@app.delete("/products/{id}",response_model=dict)
def delete_product(id:int, db:OrmSession=Depends(get_db)):
    db_product=db.query(database_model.Product).filter(database_model.Product.id==id).first()
    if not db_product:
        raise HTTPException(status_code=404,detail="Product not found") 
    db.delete(db_product)
    db.commit() 

    return {"message":"Product deleted successfully"}


from fastapi.middleware.cors import CORSMiddleware
# ✅ Allow React frontend (port 3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

