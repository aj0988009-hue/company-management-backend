from pydantic import BaseModel, Field
from typing import Optional, Literal
Currency = Literal["AFN", "USD"]
class SetupIn(BaseModel):
    username: str
    password: str = Field(min_length=8)
    full_name: str
class LoginIn(BaseModel):
    username: str
    password: str
class StaffIn(BaseModel):
    username: str
    password: str = Field(min_length=8)
    full_name: str
    role: Literal["manager", "employee"]
class CustomerIn(BaseModel):
    name: str
    phone: str = ""
    address: str = ""
class ProductIn(BaseModel):
    name: str
    sku: str
    category: str = ""
    unit: str = "piece"
    purchase_price: float = Field(ge=0)
    sale_price: float = Field(ge=0)
    stock: float = Field(default=0, ge=0)
    low_stock_level: float = Field(default=0, ge=0)
class SaleLineIn(BaseModel):
    product_id: int
    quantity: float = Field(gt=0)
    unit_price: Optional[float] = Field(default=None, ge=0)
class SaleIn(BaseModel):
    customer_id: Optional[int] = None
    currency: Currency
    items: list[SaleLineIn] = Field(min_length=1)
    discount: float = Field(default=0, ge=0)
    paid: float = Field(default=0, ge=0)
    note: str = ""
class PaymentIn(BaseModel):
    amount: float = Field(gt=0)
    method: str = "cash"
    note: str = ""
class ExpenseIn(BaseModel):
    title: str
    category: str = ""
    amount: float = Field(gt=0)
    currency: Currency
    method: str = "cash"
    note: str = ""
class RateIn(BaseModel):
    afn_per_usd: float = Field(gt=0)
