from fastapi import FastAPI
from app.api.routes.score_and_pdf_router import router
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from db.seed_data import UserSeeder
from contextlib import asynccontextmanager
from db.db import DBInitializer
from loguru import logger


db = DBInitializer()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Runs BEFORE the app starts and AFTER the app stops.
    We seed the DB here.
    """
    logger.info("Starting application lifespan...")
    await UserSeeder().insert_users()
    logger.success("Database check/seed complete. App is ready!")

    # Pass control to FastAPI
    yield

    logger.info("Application shutdown complete.")

app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,   # allow all origins, any domain, any port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)