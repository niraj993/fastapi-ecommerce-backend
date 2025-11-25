from pydantic import BaseModel,Field
from typing import Any,Annotated,Optional,Dict


class ResponsePayloadSchema(BaseModel):
    message:Annotated[str,Field(...,
                    description="Response message indicating the result of the operation",
                    example="Email request queued successfully")]
    status_code:Annotated[int,Field(...,
                    description="HTTP status code of the response",
                    example=200)]
    
    content:Optional[Dict[str, Any]] = Field(
            default=None,
            description="Optional metadata for tracing/debugging",
            example={"message_id": "abc123", "timestamp": "2025-07-16T06:30:00Z"}
        )
    