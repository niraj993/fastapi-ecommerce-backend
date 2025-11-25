from pydantic import BaseModel, Field, EmailStr, validator
from configs.regex import FULL_NAME_REGEX_PATTERN 





class UserRegisterSchema(BaseModel):
    full_name: str = Field(
        ..., 
        min_length=2, 
        max_length=50, 
        pattern=FULL_NAME_REGEX_PATTERN,
        example="Papa",
        description="Full name must contain only alphabetic characters and spaces (no numbers or special characters allowed)."
    )

    email: EmailStr = Field(...,example='niraj@elcom.digital',description="Valid email is required")

    phone: str = Field(
        ..., 
        min_length=10, 
        max_length=15,
        example=8765432345,
        description="Phone must be 10–15 digits"
    )

    password: str = Field(
        ..., 
        min_length=6, 
        max_length=16,
        example="niraj@12345",
        description="Password must be 6–16 characters"
    )


    @validator("full_name")
    def full_name_not_empty(cls, v: str) -> str:
        clean_full_name:str = v.strip()
        if not clean_full_name:
            raise ValueError("Full name cannot be empty or whitespace")
        return clean_full_name

     