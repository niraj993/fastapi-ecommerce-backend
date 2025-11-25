from typing import List

MESSAGE:str = "message"
HOME:str = "home"
HEALTH_CHECK:str = "health-check"
CLIENT_HOST:str = "client_host"
CLIENT_PORT:str = "client_port"
METHOD :str= "method"
URL:str = "url"
LOGIN:str = "login"
REGISTER:str = "register"
FROM:str = "from"
TO:str = "to"
SUBJECT:str = "subject"
HTML="html"
WELCOME_SUBJECT:str = "Welcome to Nosky Backup Pro"
TEMPLATES:str = "templates"
WELCOME_EMAIL_HTML:str ="welcome_email.html"



ALLOWED_ORIGINS:List[str] = [
    "https://www.flipkart.com",
    "https://admin.flipkart.com",
    "https://partner.flipkart.com",
]

ALLOWED_HEADERS:List[str] = [
    "Authorization",
    "Content-Type",
    "Accept",
]

API_VERSION:str = "v1"
API:str = 'api'
AUTH:str = "auth"

ALLOW_CREDENTIALS:bool = True

CORS_MAX_AGE:int = 3600  


APP_TITLE: str = "Flipkart E-Commerce API"
APP_VERSION: str = "1.0.0"
APP_DESCRIPTION: str = """
Flipkart E-Commerce API provides high-performance endpoints for product management,
orders, users, inventory, and payment operations. It is designed for scalable online
shopping platforms.

## Features
- Product listing, filtering, and search
- Add to cart, remove from cart, update cart
- Order placement, tracking, and history
- User authentication (JWT-based)
- Inventory management
- Admin-level product & category management
- Secure token-based access
- Developer-friendly API documentation
"""

CONTACT_NAME: str = "Flipkart API Support Team"
CONTACT_EMAIL: str = "support@flipkartapi.com"
CONTACT_URL: str = "https://www.flipkartapi.com/contact"

TERMS_OF_SERVICE_URL: str = "https://www.flipkartapi.com/terms"
LICENSE_NAME: str = "MIT License"
LICENSE_URL: str = "https://opensource.org/licenses/MIT"

ALLOWED_METHODS = ("GET", "POST", "PUT", "PATCH", "DELETE")
SECRET_STRING = "SecretString"

