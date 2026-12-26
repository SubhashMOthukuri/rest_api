from fastapi import Request
from fastapi.responses import JSONResponse

async def database_integrity_handler(
        request: Request,
        exc: Exception):
    return JSONResponse(
        status_code=409,
        content = {
            "error":{
                "code": "RESOURCE_CONFLICT",
                "message": "A user with this email already exist."
            }
        }
    )

async def internal_error_handler(
        request: Request,
        exc: Exception,):
    return JSONResponse(
        status_code=500,
        content = {
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occured."
            }
        }
    )
