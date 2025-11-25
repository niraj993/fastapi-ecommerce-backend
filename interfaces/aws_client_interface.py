from configs.aws_db_config import AWS_REGION
from configs.aws_db_config import AWS_S3,AWS_REGION
from services.aws_client_manager import AwsClientManager
 


class AwsClient:
    def __init__(self,aws_region:str = AWS_REGION,aws_service:str=AWS_S3)->None:
        self.client = AwsClientManager.get_client(service_name=aws_service, region_name=aws_region)


    