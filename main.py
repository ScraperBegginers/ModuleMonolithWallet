from contextlib import asynccontextmanager

from fastapi import FastAPI, APIRouter

from app.core.db import init_db, close_db
from app.modules.users.presentation.routes import router as users_router
from app.modules.wallets.presentation.routes import router as wallets_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()

    yield

    await close_db()
app = FastAPI(lifespan=lifespan)

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(users_router, prefix="/users")
api_router.include_router(wallets_router, prefix="/wallets")
app.include_router(api_router)

