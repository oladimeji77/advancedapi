from fastapi import APIRouter, Depends, HTTPException, status, Query, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas import schemas
from dotenv import load_dotenv
from app.core.logger import logger
from app.core.email import create_message, mail
import os
import pyotp


load_dotenv()

router = APIRouter(prefix="/bulkmail", tags=["MAIL SENDER"])


async def send_mail_logic(emails: schemas.Emailmodel, main_subject: str):
    email = emails.addresses
    html = "<h1>Welcome to Oladimeji world</h1>"
    message = create_message(
        recipients=email,
        subject=f"Welcome {main_subject}",
        body=html
    )
    await mail.send_message(message)

@router.post("/send_bulk_mail")
async def send_mail(emails: schemas.Emailmodel, main_subject: str, background_tasks: BackgroundTasks):
    sender = background_tasks.add_task(send_mail_logic, emails, main_subject)
    return {"message": "email sent sucessfully"}

