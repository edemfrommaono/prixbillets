from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError, HTTPException
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from sqlmodel import SQLModel

from apps.api.database import init_db, engine
from packages.config.settings import settings
from apps.api.routers import public, admin, auth
from apps.api.core.middleware import StandardResponseMiddleware
from apps.api.schemas.common import ErrorResponse, ErrorDetails, StandardResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create tables
    init_db()
    
    # Verify/Create Admin User (simple check for dev/demo purposes)
    from sqlmodel import Session, select
    from packages.shared_types.models import AdminUser
    from apps.api.core.security import get_password_hash
    
    with Session(engine) as session:
        statement = select(AdminUser).where(AdminUser.email == "admin@example.com")
        admin_user = session.exec(statement).first()
        if not admin_user:
            admin_user = AdminUser(
                email="admin@example.com",
                hashed_password=get_password_hash("admin"),
                is_active=True,
                role="admin"
            )
            session.add(admin_user)
            session.commit()
            print("Created default admin user: admin@example.com / admin")
            
    yield
    # Shutdown

app = FastAPI(
    title="West Africa Airfare Watch API",
    lifespan=lifespan
)

# Middleware
app.add_middleware(StandardResponseMiddleware)

# Routers
app.include_router(auth.router)
app.include_router(public.router)
app.include_router(admin.router)


# Exception Handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=StandardResponse(
            error=ErrorDetails(
                code=str(exc.status_code),
                message=exc.detail
            ).dict()
        ).dict(),
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=StandardResponse(
            error=ErrorDetails(
                code="VALIDATION_ERROR",
                message="Validation Error",
                details=exc.errors()
            ).dict()
        ).dict(),
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    import traceback
    traceback.print_exc()
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content=StandardResponse(
            error=ErrorDetails(
                code="INTERNAL_SERVER_ERROR",
                message="Internal Server Error"
            ).dict()
        ).dict(),
    )

@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok", "version": "0.1.0"}

@app.get("/config-check", tags=["health"])
def config_check():
    return {
        "db_url": settings.DATABASE_URL.split("@")[-1], # Masked
        "redis_url": settings.REDIS_URL.split("@")[-1] # Masked
    }
