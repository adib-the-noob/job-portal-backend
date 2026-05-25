from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from config import settings
from database import init_database
from router.jobs import job_router
from router.auth import auth_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan events for database connection"""
    # Startup
    client = await init_database()
    print("✅ Database connected successfully")
    yield
    # Shutdown
    print("🔄 Closing database connection...")
    client.close()


app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(job_router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Job Search API",
        "version": settings.API_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
