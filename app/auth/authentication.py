from functools import lru_cache
from typing import Any

import jwt

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jwt.exceptions import PyJWKClientConnectionError, PyJWKClientError

from app.config import settings

bearer = HTTPBearer()


@lru_cache(maxsize=4)
def _get_jwks_client(jwks_url: str) -> jwt.PyJWKClient:
    return jwt.PyJWKClient(jwks_url, timeout=5)


def require_authenticated_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer)
) -> dict[str, Any]:
    jwks_url = settings.JWT_JWKS_URL
    issuer = settings.JWT_ISSUER
    audience = settings.JWT_AUDIENCE

    if not jwks_url or not issuer or not audience:
        raise HTTPException(
            status_code=503,
            detail="JWT authentication is not configured",
        )

    try:
        token = credentials.credentials
        signing_key = _get_jwks_client(jwks_url).get_signing_key_from_jwt(token)
        return jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            issuer=issuer,
            audience=audience,
        )

    except PyJWKClientConnectionError:
        raise HTTPException(
            status_code=503,
            detail="JWT signing keys are unavailable",
        ) from None
    except PyJWKClientError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
        ) from None
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token",
        ) from None
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=503,
            detail="JWT verification is misconfigured",
        ) from None