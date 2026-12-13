from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import relationship
from database import Base


class Role(Base):
    __tablename__ = "roles"

    role_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)  # Owner/Admin, Supervisor, Worker

    users = relationship("User", back_populates="role")


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, nullable=True)
    password_hash = Column(String, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.role_id"), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    role = relationship("Role", back_populates="users")
    created_customers = relationship("Customer", back_populates="creator")
    created_work_orders = relationship(
        "WorkOrder", foreign_keys="WorkOrder.created_by", back_populates="creator"
    )
    confirmed_work_orders = relationship(
        "WorkOrder", foreign_keys="WorkOrder.confirmed_by", back_populates="confirmer"
    )
    assigned_job_stages = relationship("JobStage", back_populates="assignee")
    stock_movements = relationship("StockMovement", back_populates="creator")
    requested_ai_orders = relationship(
        "AIOrderRequest", foreign_keys="AIOrderRequest.requested_by", back_populates="requester"
    )
    reviewed_ai_orders = relationship(
        "AIOrderRequest", foreign_keys="AIOrderRequest.reviewed_by", back_populates="reviewer"
    )


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    email = Column(String, nullable=True)
    address = Column(Text, nullable=True)
    created_by = Column(Integer, ForeignKey("users.user_id"), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    creator = relationship("User", back_populates="created_customers")
    work_orders = relationship("WorkOrder", back_populates="customer")


class ProductType(Base):
    __tablename__ = "product_types"

    product_type_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(Text, nullable=True)

    work_orders = relationship("WorkOrder", back_populates="product_type")


class WorkOrder(Base):
    __tablename__ = "work_orders"
    __table_args__ = (
        CheckConstraint("width > 0", name="ck_work_orders_width_positive"),
        CheckConstraint("height > 0", name="ck_work_orders_height_positive"),
        CheckConstraint("quantity >= 1", name="ck_work_orders_quantity_min"),
        CheckConstraint("due_date >= order_date", name="ck_work_orders_due_after_order"),
    )

    work_order_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    order_no = Column(String, unique=True, nullable=False)  # WO-2026-0041
    customer_id = Column(Integer, ForeignKey("customers.customer_id"), nullable=False)
    product_type_id = Column(Integer, ForeignKey("product_types.product_type_id"), nullable=False)
    title = Column(String, nullable=False)
    width = Column(Numeric, nullable=True)
    height = Column(Numeric, nullable=True)
    size_unit = Column(String, nullable=True)  # ft, in, mm
    design_notes = Column(Text, nullable=True)
    finish = Column(String, nullable=True)
    quantity = Column(Integer, nullable=False)
    source = Column(String, nullable=True)  # Manual, AI
    order_date = Column(Date, nullable=False)
    due_date = Column(Date, nullable=False)
    status = Column(String, nullable=False)  # Draft, Confirmed, In production, Ready for dispatch, Delivered, Cancelled
    created_by = Column(Integer, ForeignKey("users.user_id"), nullable=True)
    confirmed_by = Column(Integer, ForeignKey("users.user_id"), nullable=True)
    confirmed_at = Column(DateTime, nullable=True)
    delivered_at = Column(DateTime, nullable=True)
    cancel_reason = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(DateTime, nullable=True, onupdate=func.now())

    customer = relationship("Customer", back_populates="work_orders")
    product_type = relationship("ProductType", back_populates="work_orders")
    creator = relationship("User", foreign_keys=[created_by], back_populates="created_work_orders")
    confirmer = relationship("User", foreign_keys=[confirmed_by], back_populates="confirmed_work_orders")
    job_stages = relationship("JobStage", back_populates="work_order")
    stock_movements = relationship("StockMovement", back_populates="work_order")
    ai_order_request = relationship("AIOrderRequest", back_populates="work_order", uselist=False)


class Stage(Base):
    __tablename__ = "stages"

    stage_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)
    sequence_no = Column(Integer, unique=True, nullable=False)  # 1-6

    job_stages = relationship("JobStage", back_populates="stage")


class JobStage(Base):
    __tablename__ = "job_stages"
    __table_args__ = (
        UniqueConstraint("work_order_id", "stage_id", "attempt_no", name="uq_job_stages_attempt"),
        CheckConstraint("finished_at > started_at", name="ck_job_stages_finished_after_started"),
    )

    job_stage_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    work_order_id = Column(Integer, ForeignKey("work_orders.work_order_id"), nullable=False)
    stage_id = Column(Integer, ForeignKey("stages.stage_id"), nullable=False)
    attempt_no = Column(Integer, nullable=False, default=1)
    assigned_to = Column(Integer, ForeignKey("users.user_id"), nullable=True)
    status = Column(String, nullable=False)
    started_at = Column(DateTime, nullable=True)
    finished_at = Column(DateTime, nullable=True)
    qc_result = Column(String, nullable=True)  # Pass, Fail (QC stage only)
    note = Column(Text, nullable=True)
    updated_at = Column(DateTime, nullable=True, onupdate=func.now())

    work_order = relationship("WorkOrder", back_populates="job_stages")
    stage = relationship("Stage", back_populates="job_stages")
    assignee = relationship("User", back_populates="assigned_job_stages")
    stock_movements = relationship("StockMovement", back_populates="job_stage")


class Material(Base):
    __tablename__ = "materials"
    __table_args__ = (
        CheckConstraint("current_qty >= 0", name="ck_materials_current_qty_non_negative"),
    )

    material_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, unique=True, nullable=False)
    category = Column(String, nullable=False)  # Pipe, Bar, Sheet, Consumable, Paint
    unit = Column(String, nullable=False)
    current_qty = Column(Numeric, nullable=False, default=0)
    min_qty = Column(Numeric, nullable=False, default=0)
    is_active = Column(Boolean, default=True)

    stock_movements = relationship("StockMovement", back_populates="material")


class StockMovement(Base):
    __tablename__ = "stock_movements"

    movement_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    material_id = Column(Integer, ForeignKey("materials.material_id"), nullable=False)
    movement_type = Column(String, nullable=False)  # Receive, Issue, Adjust
    quantity = Column(Numeric, nullable=False)
    work_order_id = Column(Integer, ForeignKey("work_orders.work_order_id"), nullable=True)
    job_stage_id = Column(Integer, ForeignKey("job_stages.job_stage_id"), nullable=True)
    supplier_name = Column(String, nullable=True)  # Receive
    reason = Column(Text, nullable=True)  # required for Adjust
    created_by = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    material = relationship("Material", back_populates="stock_movements")
    work_order = relationship("WorkOrder", back_populates="stock_movements")
    job_stage = relationship("JobStage", back_populates="stock_movements")
    creator = relationship("User", back_populates="stock_movements")


class AIOrderRequest(Base):
    __tablename__ = "ai_order_requests"

    request_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    raw_message = Column(Text, nullable=False)
    ai_response = Column(JSON, nullable=True)
    work_order_id = Column(Integer, ForeignKey("work_orders.work_order_id"), unique=True, nullable=True)
    requested_by = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    requested_at = Column(DateTime, nullable=False, server_default=func.now())
    outcome = Column(String, nullable=True)  # Pending, Confirmed, Edited and confirmed, Rejected
    reviewed_by = Column(Integer, ForeignKey("users.user_id"), nullable=True)
    reviewed_at = Column(DateTime, nullable=True)

    work_order = relationship("WorkOrder", back_populates="ai_order_request")
    requester = relationship("User", foreign_keys=[requested_by], back_populates="requested_ai_orders")
    reviewer = relationship("User", foreign_keys=[reviewed_by], back_populates="reviewed_ai_orders")