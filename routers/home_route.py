from fastapi import APIRouter
from configs.endpoints import HELTH_CHECK_ENDPOINT,HOME_ENDPOINT
from configs.constants import HOME,HEALTH_CHECK,CLIENT_HOST,CLIENT_PORT,METHOD,URL
from fastapi.requests import Request
from configs.response_messages import HEALTHY_MESSAGE,SERVER_RUNNING_MESSAGE
from schemas.response_payload_schema import ResponsePayloadSchema


router:APIRouter = APIRouter(tags=[HOME])


@router.get(path=HOME_ENDPOINT,response_model=ResponsePayloadSchema,tags=[HOME])
async def home(request:Request)->ResponsePayloadSchema:
    return ResponsePayloadSchema(
        message=SERVER_RUNNING_MESSAGE,
        status_code=200,
        content={
            CLIENT_HOST:request.client.host,
            CLIENT_PORT:request.client.port,
            METHOD:request.method,
            URL:str(request.url)
        }
    )



@router.get(path=HELTH_CHECK_ENDPOINT,response_model=ResponsePayloadSchema,tags=[HEALTH_CHECK])
async def health_check(request:Request)->ResponsePayloadSchema:
    return ResponsePayloadSchema(
        message=HEALTHY_MESSAGE,
        status_code=200
    )