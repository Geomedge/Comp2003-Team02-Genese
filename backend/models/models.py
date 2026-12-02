from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    level = Column(Integer, nullable=False)
    name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    order_work = relationship("OrderWork", back_populates="user")

class ProdStage(Base):
    __tablename__ = "prod_stages"

    stage_id = Column(Integer, primary_key=True, index=True)
    stage_name = Column(String, nullable=False)

    orders = relationship("Order", back_populates="stage")
    order_work = relationship("OrderWork", back_populates="stage")


class CustomerDetails(Base):
    __tablename__ = "customer_details"

    customer_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    number = Column(String, nullable=False)

    orders = relationship("Order", back_populates="customer")


class Material(Base):
    __tablename__ = "materials"

    material_id = Column(Integer, primary_key=True, index=True)
    material = Column(String, nullable=False)

    stock = relationship("Stock", back_populates="material")
    product_specs = relationship("ProductSpecs", back_populates="material")


class Stock(Base):
    __tablename__ = "stock"

    stock_id = Column(Integer, primary_key=True, index=True)
    amount = Column(Integer, nullable=False)
    min_amount = Column(Integer, nullable=False)
    threshold = Column(Integer, nullable=False)
    material_id = Column(Integer, ForeignKey("materials.material_id"), nullable=False)

    material = relationship("Material", back_populates="stock")


class ProductSpecs(Base):
    __tablename__ = "product_specs"

    product_id = Column(Integer, primary_key=True, index=True)
    size_x = Column(Integer, nullable=False)
    size_y = Column(Integer, nullable=False)
    shape = Column(String, nullable=False)
    material_id = Column(Integer, ForeignKey("materials.material_id"), nullable=False)

    material = relationship("Material", back_populates="product_specs")
    orders = relationship("Order", back_populates="product")


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True, index=True)
    due_date = Column(DateTime, nullable=False)
    quantity = Column(Integer, nullable=False)
    product_id = Column(Integer, ForeignKey("product_specs.product_id"), nullable=False)
    prod_stage_id = Column(Integer, ForeignKey("prod_stages.stage_id"), nullable=False)
    customer_id = Column(Integer, ForeignKey("customer_details.customer_id"), nullable=False)

    product = relationship("ProductSpecs", back_populates="orders")
    stage = relationship("ProdStage", back_populates="orders")
    customer = relationship("CustomerDetails", back_populates="orders")
    order_work = relationship("OrderWork", back_populates="order")


class OrderWork(Base):
    __tablename__ = "order_work"

    log_id = Column(Integer, primary_key=True, index=True)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=True)
    latest_log = Column(Boolean, default=True, nullable=False)
    order_id = Column(Integer, ForeignKey("orders.order_id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    stage_id = Column(Integer, ForeignKey("prod_stages.stage_id"), nullable=False)

    order = relationship("Order", back_populates="order_work")
    user = relationship("User", back_populates="order_work")
    stage = relationship("ProdStage", back_populates="order_work")
