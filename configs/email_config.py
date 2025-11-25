from configs.aws_db_config import SMTP_HOST,SMTP_PASSWORD,SMTP_PORT,SMTP_USERNAME,FROM_EMAIL
from services.aws_secretmanager_service import SecretManager


secret_manager_obj:SecretManager = SecretManager() 


class EmailSmtpConfig:
    def __init__(self)->None:
        secret_dict:dict = secret_manager_obj.fetch_secret()
        self.smtp_host:str = secret_dict[SMTP_HOST]
        self.smtp_username:str = secret_dict[SMTP_USERNAME]
        self.smtp_password:str = secret_dict[SMTP_PASSWORD]
        self.from_email:str = secret_dict[FROM_EMAIL]
        self.smtp_port:int = SMTP_PORT