from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from app.api.routes import bonds, mutual_funds, shares, admin
from app.auth import auth
from app.db.database import init_db
from app.core import otp_sender, bulkMail
from app.core.logger import logger
from starlette.middleware.base import BaseHTTPMiddleware
import time
import os
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()



@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()   #this initializes and creates the tables
    logger.info("database confirmed started")
    logger.info("Application fully started")
    yield
    logger.info("Application stopped")

app = FastAPI(lifespan=lifespan, description=os.getenv("project_description"), title=os.getenv("project_title"), tags=["Say Hi!!!"])
logger.info("Starting the app backend")

# Middleware to log requests & responses
class LogMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        logger.info(f"Incoming request: {request.method} {request.url}")
        response = await call_next(request)
        duration = time.time() - start_time
        logger.info(f"Response: {response.status_code} ({duration:.2f}s) for {request.method} {request.url}")
        return response

origins = [
    "http://localhost:5173",  # React dev server
    "http://127.0.0.1:5173",  # sometimes needed too
    "*"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #origins,  # You can also use ["*"] for all origins during development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(LogMiddleware) 
logger.info("Attempting database initialization")
# Initialize the database


@app.get("/test")
async def micCheck():
    logger.info("Request to test the test endpoint")
    return {"message": os.getenv("WELCOME_MESSAGE")} 

@app.get("/path/{age}")
async def name(name: str, age: int):
    return {"message": f"my name is {name}", "age": age}
#age is path param and name is query param

app.include_router(bonds.router)
app.include_router(shares.router)
app.include_router(mutual_funds.router)
app.include_router(admin.router)
app.include_router(otp_sender.router)
app.include_router(bulkMail.router)
app.include_router(auth.router)


