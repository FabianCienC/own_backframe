from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
from jose import JWTError

from app.core.config import settings
from app.core.security import decode_access_token


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Read token from cookie
        token = request.cookies.get(settings.COOKIE_NAME)
        if token:
            try:
                payload = decode_access_token(token)
                sub = payload.get("sub")
                # Set user id in request.state. Keep it minimal to avoid DB lookups here.
                try:
                    user_id = int(sub)
                except Exception:
                    user_id = sub
                request.state.user = user_id
            except JWTError:
                request.state.user = None
        else:
            request.state.user = None

        response: Response = await call_next(request)
        return response