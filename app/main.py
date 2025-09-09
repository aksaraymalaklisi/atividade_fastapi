from fastapi import FastAPI
from app.routers.users import router
from app.db import ensure_indexes
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
	await ensure_indexes()
	yield

app = FastAPI(lifespan=lifespan)
app.include_router(router)
