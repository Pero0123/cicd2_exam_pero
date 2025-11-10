# app/main.py
from typing import Optional

from contextlib import asynccontextmanager
from typing import List, Optional
from fastapi import FastAPI, Depends, HTTPException, status, response_model
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import engine, SessionLocal
from app.models import Base
#from app.schemas import 

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup (dev/exam). Prefer Alembic in production.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)

def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except:
        db.rollback()
        raise
    finally:
        db.close()


# ---- Health ----
@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/customers", response_model=CustomerRead, status_code=201)
def addCustomer(payload:CustomerRead, db:Session=Depends(get_db)):
    customer = CustomerDB(**payload.model_dump())
    db.add(customer)
    try:
        db.commit()
        db.refresh(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code = 404, detail = "customer already exists")

@app.get("/api/customers", response_model=list[CustomerRead],status_code=200)
def get_customers(db:Session=Depends(get_db)):
    stmt = select(CustomerDB).order_by(customer_id)
    result = db.execute(stmt)
    customers = result.scalars().all()
    return customers

@app.get("/api/customers/{id}",response_model =CustomerRead)
def get_customer(customer_id:int, db:Session=Depends(get_db),status_code=200):
    customer = db.get(CustomerDB, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="customer not found")
    return customer

@app.put("/api/customers/{id}",response_model =CustomerRead, status_code=200)
def update_customer(selected_id:int, payload=CustomerRead):
    if not customer:
        raise HTTPException(status_code=404, detail="user not found")
    newCustomer = CustomerDB(**payload.model_dump())
    try:
        stmt = update(CustomerDB).where(CustomerDB.id==selected_id,values(
            id = newCustomer.id
            name = newCustomer.name
            email = newCustomer.email
            customers_since = newCustomer.customer_since
        ))
    except IntegrityError:
        db.rollback
        raise HTTPException(status_code = 404, details="an error occured")

@app.patch("/api/customers/{id}",response_model =CustomerRead,status_code = 200)
def patch_customer(selected_id:int, payload=CustomerRead):
    db_customer=db.query(CustomerDB.id == selected_id.first())
    if not db_customer:
        raise HTTPException(status_code=404, detail="Custmer not found")
    updateData = payload.model_dump(exclude_unset=True)
    for i, value in updateData.items():
        setattr(db_customer,i, value)
    try:
        db.add(db_customer)
        db.commit()
        db.refresh(db_customer)
    except: db.rollback
    return db_customer

@app.delete("/api/customers/{id}")
def get_customer(customer_id:int, db:Session=Depends(get_db),status_code=204):
        customer = db.get(CustomerDB, customer_id)
        if not customer:
            raise HTTPException(status_code=404, detail="customer not found")
        db.delete(customer)
        db.commit()
        return Respons(status_code=204)

@app.post("/api/orders",response_model=CustomerRead, status_code=201)
def add_order(payload:OrderReadRead, db:Session=Depends(get_db)):
    order = OrderDB(**payload.model_dump())
    db.add(order)
    try:
        db.commit()
        db.refresh(order)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code = 404, detail = "customer already exists")

@app.get("/api/orders", response_model=list[OrderRead],status_code=200)
def get_orders(db:Session=Depends(get_db)):
    stmt = select(OrderDB).order_by(order_id)
    result = db.execute(stmt)
    orders = result.scalars().all()
    return orders


@app.get("/api/orders/{id}",response_model =OrderRead)
def get_customer(order_id:int, db:Session=Depends(get_db),status_code=200):
    order = db.get(OrderDB, order_id)
    if not order:
        raise HTTPException(status_code=404, detail="order not found")
    return order