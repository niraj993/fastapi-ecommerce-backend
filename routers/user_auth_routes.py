from fastapi import APIRouter,Depends
from configs.constants import AUTH,LOGIN,REGISTER
from configs.endpoints import LOGIN_ENDPOINT,REGISTER_ENDPOINT
from schemas.response_payload_schema import ResponsePayloadSchema
from fastapi.requests import Request
from schemas.auth_schemas.register_schema import UserRegisterSchema
from sqlalchemy.orm import Session
from db.base import get_db
from controllers.user_auth_controller import UserAuthController
from fastapi import HTTPException,BackgroundTasks


router:APIRouter = APIRouter(tags=[AUTH])
auth_controller:UserAuthController = UserAuthController()


@router.post(path=REGISTER_ENDPOINT,response_model=ResponsePayloadSchema,tags=[REGISTER])
async def register(request:Request,register_payload:UserRegisterSchema,background_tasks:BackgroundTasks,db: Session = Depends(get_db))->ResponsePayloadSchema|HTTPException:
        try:
            return await auth_controller.sign_up_user(register_payload=register_payload,background_tasks=background_tasks, db=db)
        except Exception as e:
             raise HTTPException(status_code=500,detail=str(e))
   



@router.post(path=LOGIN_ENDPOINT,response_model=ResponsePayloadSchema,tags=[LOGIN])
async def login(request:Request)->ResponsePayloadSchema:
    return ResponsePayloadSchema(
        message="",
        status_code=200
    )