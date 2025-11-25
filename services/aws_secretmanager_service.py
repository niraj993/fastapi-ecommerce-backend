from interfaces.aws_client_interface import AwsClient
from configs.aws_db_config import AWS_SECRET_MANAGER_SERVICE,AWS_SECRET_NAME
from typing import Dict
from configs.constants import SECRET_STRING
import json
from botocore.exceptions import ClientError



class SecretManager(AwsClient):
    _instance = None

    def __new__(cls, aws_secret_name: str = AWS_SECRET_NAME):
        if cls._instance is None:
            cls._instance = super(SecretManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self, aws_secret_name: str = AWS_SECRET_NAME) -> None:
        if self._initialized:
            return
        super().__init__(aws_service=AWS_SECRET_MANAGER_SERVICE)
        self.aws_secret_name = aws_secret_name
        self._initialized = True

    def fetch_secret(self) -> Dict:
        try:
            aws_response = self.client.get_secret_value(SecretId=self.aws_secret_name)
            return json.loads(aws_response[SECRET_STRING])
        except ClientError as e:
            raise e
