from typing import Annotated, Optional
from pydantic import BaseModel, EmailStr, Field, StringConstraints, ConfigDict

class CustomerRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: Annotated[str, StringConstraints(min_length(1), max_length(100))]
    email: EmailStr
    customer_since: Annotated[int, Ge(2000), Le(2100)]


class OrderRead(BaseModel):
    id: int
    order_number: int
    total_cents: Annotated[int, Ge(1), Le(1000000)]
    customer_id: int
