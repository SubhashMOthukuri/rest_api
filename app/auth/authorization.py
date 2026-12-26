from fastapi import Depends, HTTPException, status

from app.auth.authentication import require_authenticated_user

ROLE_CLAIM = "https://user-create-api/roles"


def require_role(required_role: str):

    def role_checker(
        user: dict = Depends(require_authenticated_user)
    ):
        user_roles = user.get(ROLE_CLAIM, [])

        if required_role not in user_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to access this resource",
            )

        return user

    return role_checker