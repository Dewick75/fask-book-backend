# api/index.py
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import IntegrityError

# Import your router (adjust path if needed)
from app.api.v1.endpoints.library import router

# Optional: import other things you need (models, etc.)

app = FastAPI(
    title="Library Management System - Era Biz Internship",
    description="FastAPI + Supabase backend for internship evaluation"
)

# Global exception handler for duplicate key errors (nice touch)
@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    if "unique constraint" in str(exc).lower():
        return JSONResponse(
            status_code=409,
            content={"detail": "Unique constraint violation - value already exists (e.g. duplicate ISBN or email)"}
        )
    return JSONResponse(
        status_code=500,
        content={"detail": "Database error"}
    )

# CORS – update origins for production later
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "*"],  # "*" for testing only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Attach your router
app.include_router(router)

# IMPORTANT: DO NOT auto-create tables on startup in serverless
# Vercel functions are stateless → cold starts happen often
# Solution options:
# 1. Run create_db_and_tables() manually once from your local machine
# 2. Use Alembic migrations (better for production)
# 3. Let Supabase auto-handle schema if you define tables via dashboard
# from app.database.session import create_db_and_tables
# @app.on_event("startup")
# def startup_event():
#     create_db_and_tables()   ← COMMENT THIS OUT or REMOVE

# No if __name__ block needed – Vercel calls 'app' directly