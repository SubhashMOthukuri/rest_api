from fastapi import FastAPI
from sqlalchemy.exc import IntegrityError

from app.api.routes.user import router
from app.exceptions.handlers import (
    database_integrity_handler,
    internal_error_handler
)

app = FastAPI(
    title="Production User Service",
    version="1.0.0",
    docs_url=None,
    redoc_url=None
)

app.include_router(router)

app.add_exception_handler(
    IntegrityError,
    database_integrity_handler
)

app.add_exception_handler(
    Exception,
    internal_error_handler
)