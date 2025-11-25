from fastapi import HTTPException
import re
from configs.regex import PASSWORD_REGEX_PATTERN
from configs.response_messages import PHONE_DIGIT_VALIDATE_MESSAGE,PHONE_NUMBER_VALIDATE_MESSAGE,PASSWORD_VALIDATE_MESSAGE
from sqlalchemy.orm import Session
from models.user_model import UserModel



def get_user_by_email(email:str,db: Session)->UserModel | None:
        return db.query(UserModel).filter(UserModel.email == email).first()
    

def get_user_by_phone(phone:str,db: Session)->UserModel | None:
        return db.query(UserModel).filter(UserModel.phone == phone).first()


def validate_phone(phone_number:str)->str|HTTPException:
    if not phone_number.isdigit():
        raise HTTPException(PHONE_DIGIT_VALIDATE_MESSAGE)
    if len(phone_number) < 10 or len(phone_number) > 15:
        raise HTTPException(PHONE_NUMBER_VALIDATE_MESSAGE)
    return phone_number.strip()



def validate_password(password:str)->str|HTTPException:
    if not re.match(PASSWORD_REGEX_PATTERN,password):
        raise HTTPException(PASSWORD_VALIDATE_MESSAGE)
    return password.strip()












