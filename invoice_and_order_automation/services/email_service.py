from typing import List
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from .secret_manager_service import get_db_secret
from configs.constants import EMAIL,PASSWORD
from configs.aws_db_creds import AWS_EMAIL_SECRET_NAME
import smtplib


def send_email(subject: str, html_body: str, to_email: List[str]) -> None:
    creds: dict = get_db_secret(secret_name=AWS_EMAIL_SECRET_NAME)
    
    from_email: str = creds[EMAIL]
    smtp_server: str = 'smtp.gmail.com'
    smtp_port: int = 587   
    smtp_user: str = from_email
    smtp_pass: str = creds[PASSWORD]

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = ", ".join(to_email)
    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.sendmail(from_email, to_email, msg.as_string())
