from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from apps.api.schemas.common import StandardResponse, ErrorDetails, ErrorResponse
import traceback
import json

class StandardResponseMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)
            
            # Skip if not JSON or already standard (e.g., error handled by exception handler)
            if response.headers.get("content-type") != "application/json" or response.status_code >= 400:
                 return response
            
            # Consuming the response body to wrap it
            body = [section async for section in response.body_iterator]
            response.body_iterator = iter(body)
            body_content = b"".join(body)
            
            try:
                data = json.loads(body_content)
            except json.JSONDecodeError:
                return response
            
            # Check if already wrapped (standard response)
            if isinstance(data, dict) and "data" in data and "meta" in data:
                return response

            wrapped_response = StandardResponse(data=data, error=None).dict()
            return JSONResponse(content=wrapped_response, status_code=response.status_code)
            
        except Exception as e:
            # Fallback for unhandled exceptions (should be caught by exception handler usually)
            print(f"Unhandled Middleware Exception: {e}")
            traceback.print_exc()
            return JSONResponse(
                status_code=500,
                content=StandardResponse(
                    error=ErrorDetails(code="INTERNAL_SERVER_ERROR", message="Internal Server Error").dict()
                ).dict()
            )
