from schemas.auth_schemas.register_schema import UserRegisterSchema
from schemas.response_payload_schema import ResponsePayloadSchema
from sqlalchemy.orm import Session
from models.user_model import UserModel
from fastapi import HTTPException
from configs.response_messages import EMAIL_ALREADY_REGIS,USER_REGISTER_SUCCESSFULLY,PHONE_NUMBER_ALREADY
from utils.exception_handler import raise_http_exception
from utils.password_handler import PasswordService
from utils.user_request_validator import get_user_by_email,get_user_by_phone
from services.email_smtp_service import EmailSMTPService
from fastapi import BackgroundTasks

email_smtp_service_obj:EmailSMTPService = EmailSMTPService()
password_service:PasswordService = PasswordService()



class UserAuthController:


    async def sign_up_user(self,register_payload:UserRegisterSchema,background_tasks:BackgroundTasks,db: Session)->HTTPException|ResponsePayloadSchema:
        if get_user_by_email(email=register_payload.email,db=db):
            raise_http_exception(message=EMAIL_ALREADY_REGIS,status_code=400)
        if get_user_by_phone(phone=register_payload.phone,db=db):
            raise_http_exception(message=PHONE_NUMBER_ALREADY,status_code=400)
        hashed_password:str = password_service.hash_password(password=register_payload.password)
        new_user:UserModel = UserModel(full_name=register_payload.full_name,email=register_payload.email,phone=register_payload.phone,password_hash=hashed_password)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        background_tasks.add_task(email_smtp_service_obj.send_welcome_email,new_user.email,new_user.full_name)
        return ResponsePayloadSchema(message=USER_REGISTER_SUCCESSFULLY,status_code=201,content={"user_id":new_user.id})
                

    async def sign_in_user(self):
        pass



