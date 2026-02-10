import structlog
from fastapi import FastAPI

from app.api.routes.users import router as user_router
from app.api.exception_handlers import setup_exception_handlers
from app.logging_config import configure_logging
from app.middlewares.logging import StructLogMiddleware

configure_logging()
logger = structlog.get_logger(__name__)

app = FastAPI(title="Task User Service")

app.add_middleware(StructLogMiddleware)

setup_exception_handlers(app)
app.include_router(user_router, prefix="/api")
