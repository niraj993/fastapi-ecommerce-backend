🚀 FAST_API_ECOM — Production-Grade FastAPI Backend

A scalable, secure, and production-ready E-commerce Backend built using FastAPI, SQLAlchemy, JWT Authentication, SOLID Principles, and clean folder structure.

This backend supports:

🔐 User Authentication (Register / Login)

📦 Product & Order Management

📧 Email Notifications (SMTP)

🪝 Modular Controllers, Routers & Services

🗄️ MySQL / AWS RDS Integration

🧱 SOLID + MVC Architecture

🐳 Docker Production Deployment

📂 Environment-based configuration



📁 Project Structure
fast_api_ecom/
│── app/
│   ├── main.py
│   ├── configs/
│   │     ├── db_aws_config.py
│   │     ├── settings.py
│   ├── controllers/
│   │     ├── user_auth_controller.py
│   ├── routers/
│   │     ├── user_auth_routes.py
│   ├── schemas/
│   │     ├── register_payload_schema.py
│   ├── services/
│   │     ├── email_smtp_service.py
│   │     ├── password_handler.py
│   ├── models/
│   │     ├── user_model.py
│   ├── utils/
│   │     ├── response_payload.py
│   │     ├── user_request_payload_validation.py
│   └── templates/
│
│── requirements.txt
│── Dockerfile
│── readme.md
│── .gitignore
│── venv/


⚙️ Features

✔️ JWT-based authentication

✔️ Password hashing using bcrypt

✔️ Email sending via SMTP (Async)

✔️ Dependency Injection everywhere

✔️ Background tasks for email jobs

✔️ Modular business logic inside Services

✔️ AWS RDS ready

✔️ Docker production image


🔧 Installation (Local Development)
1️⃣ Clone the repository
git clone https://github.com/your-repo/fast_api_ecom.git
cd fast_api_ecom

2️⃣ Create Virtual Environment
python -m venv venv
source venv/Scripts/activate   # Windows


pip install -r requirements.txt


▶️ Run the Application
Development Mode

uvicorn app.main:app --reload


🧪 API Endpoints
✔ Register User

✔ Login User
POST /api/v1/auth/login

