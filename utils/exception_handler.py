from fastapi import HTTPException


def raise_http_exception(message: str, status_code: int) -> HTTPException:
    raise HTTPException(status_code=status_code,detail=message)