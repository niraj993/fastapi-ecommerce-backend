from typing import Annotated,Dict,Any
from pydantic import BaseModel, Field,Optional


class ProductRequestPayload(BaseModel):
    name: Annotated[
        str,
        Field(..., min_length=1, max_length=100, description="Name of the product", example="Wireless Mouse")
    ]
    
    description: Annotated[
        str,
        Field(..., min_length=1, max_length=255, description="Description of product", example="This product is Nice Looking")
    ]
    
    price: Annotated[
        int,
        Field(..., gt=0, description="Price of product", example=234)
    ]
    
    stock: Annotated[
        int,
        Field(..., ge=0, description="Stock of all product", example=123)
    ]




class ProductResponsePayload(BaseModel):
    status_code: Annotated[int, Field(..., description="HTTP status code", example=200)]
    message: Annotated[str, Field(..., description="Message response", example="Product created successfully")]
    data: Optional[Annotated[Dict[str, Any], Field(description="Response data", example={"id": 1, "name": "Wireless Mouse"})]] = None
