from fastapi import FastAPI
from configs.constants import APP_TITLE,ALLOWED_METHODS,APP_DESCRIPTION,APP_VERSION,CONTACT_EMAIL,CONTACT_NAME,CONTACT_URL,ALLOW_CREDENTIALS,ALLOWED_HEADERS,CORS_MAX_AGE,ALLOWED_ORIGINS,API,API_VERSION
from fastapi.middleware.cors import CORSMiddleware
from routers.home_route import router as home_router
from routers.user_auth_routes import router as auth_router
from configs.endpoints import AUTH_ENDPOINT



app:FastAPI = FastAPI(title=APP_TITLE,version=APP_VERSION,description=APP_DESCRIPTION,
              contact={
                "name": CONTACT_NAME,
                "url": CONTACT_URL,
                "email": CONTACT_EMAIL
              },
            docs_url="/docs",
            redoc_url="/redoc",
            openapi_url="/openapi.json")



app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=ALLOW_CREDENTIALS,
    allow_methods=ALLOWED_METHODS,
    allow_headers=ALLOWED_HEADERS,
    max_age=CORS_MAX_AGE,
)


prefix = f"/{API}/{API_VERSION}"

auth_prefix = f"{prefix}/{AUTH_ENDPOINT}"

app.include_router(home_router)
app.include_router(auth_router,prefix=auth_prefix)

