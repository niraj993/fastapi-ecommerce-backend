from interfaces.email_service_interface import EmailServiceInterface
from configs.email_config import EmailSmtpConfig
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from jinja2 import Template
from typing import Union
from configs.constants import FROM,TO,HTML,SUBJECT,WELCOME_SUBJECT,TEMPLATES,WELCOME_EMAIL_HTML,WELCOME_SUBJECT
from jinja2 import Environment, FileSystemLoader
from configs.endpoints import LOGIN_URL_FOR_WELCOME_EMAIL
from datetime import datetime



class EmailSMTPService(EmailServiceInterface):

    def __init__(self)->None:
        self.email_smtp_config_obj:EmailSmtpConfig = EmailSmtpConfig()
        self.template_env = Environment(loader=FileSystemLoader(TEMPLATES))

    
    def send_email(self, to: str, subject: str, body:Union[str, Template]) -> bool:
        try:
            message = body if isinstance(body, str) else body.render()
            msg = MIMEMultipart()
            msg[FROM] = self.email_smtp_config_obj.from_email
            msg[TO] = to
            msg[SUBJECT] = subject
            msg.attach(MIMEText(message, HTML))
            with smtplib.SMTP(self.email_smtp_config_obj.smtp_host, self.email_smtp_config_obj.smtp_port) as server:
                server.starttls()
                server.login(self.email_smtp_config_obj.smtp_username,self.email_smtp_config_obj.smtp_password)
                server.sendmail(self.email_smtp_config_obj.from_email, to, msg.as_string())
            return True
        except Exception as e:
            return False
        
    

    def send_welcome_email(self,email:str,full_name:str)->bool:
        template = self.template_env.get_template(WELCOME_EMAIL_HTML)
        html_content = template.render(
            full_name=full_name,
            login_url=LOGIN_URL_FOR_WELCOME_EMAIL,
            current_year=datetime.now().year
        )
        return self.send_email(
            to=email,
            subject=WELCOME_SUBJECT,
            body=html_content
        )
