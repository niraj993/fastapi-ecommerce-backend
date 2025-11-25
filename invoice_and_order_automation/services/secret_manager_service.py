import json
import boto3
from botocore.exceptions import ClientError
from configs.aws_db_creds import AWS_SECRET_MANAGER_SERVICE,AWS_REGION_NAME,AWS_SECRET_NAME



def get_db_secret(secret_name:str = AWS_SECRET_NAME,aws_region_name:str=AWS_REGION_NAME):
    secret_name = secret_name
    region_name = aws_region_name
    session = boto3.session.Session()
    client = session.client(
        service_name=AWS_SECRET_MANAGER_SERVICE,
        region_name=region_name
    )
    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        raise e
    secret = get_secret_value_response['SecretString']
    secret_dict = json.loads(secret)
    return secret_dict

