from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import defer, joinedload

from app.dependencies.get_db import DbSession
from app.utils.jwt import verify_token
from app.models import User, File
from app.models.enums import UserRole

httpBearer = HTTPBearer()

def get_current_user(db: DbSession, credentials: HTTPAuthorizationCredentials = Depends(httpBearer)):
  token = credentials.credentials

  payload = verify_token(token)
  user_id = payload.get("sub")
  college_id = payload.get("college_id")

  if not user_id or not college_id:
    raise HTTPException(
      status_code=401,
      detail="Invalid token!"
    )

  user = db.scalar(select(User)
                   .options(
                     defer(User.password_hash),
                     joinedload(User.avatar_file).load_only(File.url)
                    )
                   .where(User.id == user_id, User.college_id == college_id)
                  )
  if not user:
    raise HTTPException(
      status_code=401,
      detail="Invalid token!"
    )

  return user

def require_roles(*allowed_roles: UserRole):
  def role_checker(user: User = Depends(get_current_user)):
    if user.role not in allowed_roles:
      raise HTTPException(
        status_code=403,
        detail="You do not have access of this resource!"
      )
    return user

  return role_checker