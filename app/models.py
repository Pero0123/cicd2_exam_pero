from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import String, Integer, ForeignKey, UniqueConstraint

class Base(DeclarativeBase):
    pass

class CustomerDB(Base):
    __tablename__ = "customers"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(102), Nullable=False)
    email: Mapped[str] = mapped_column(unique=True, Nullable=False)
    customers_since: Mapped[int] = mapped_column(Integer, Nullable=False)
    orders: Mapped[list["OrdersDB"]] = relationship(back_populate = "customer_id", cascade = "all")
    

class OrdersDB(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    order_number: Mapped[int] = mapped_column(Integer, Nullable=False, unique=True)
    total_cents: Mapped[int] = mapped_column(Integer, Nullable=False)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id", ondelete="CASCADE"))
    customer: Mapped:["CustomerDB"] = relationship(back_populate="orders")
