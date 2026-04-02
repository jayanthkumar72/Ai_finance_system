from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.init_db import create_tables
from app.routes.health import router as health_router
from app.routes.transactions import router as transactions_router
from app.routes.summary import router as summary_router
from app.routes.insights import router as insights_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_allowed_origins_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, prefix=settings.API_V1_PREFIX, tags=["Health"])
app.include_router(transactions_router, prefix=settings.API_V1_PREFIX, tags=["Transactions"])
app.include_router(summary_router, prefix=settings.API_V1_PREFIX, tags=["Summary"])
app.include_router(insights_router, prefix=settings.API_V1_PREFIX, tags=["Insights"])


@app.get("/")
def root():
    return {
        "message": "Finance AI API is running",
        "docs": "/docs",
        "version": "1.0.0",
    }