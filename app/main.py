from app.database.session import create_db_and_tables
from app.api.v1.endpoints.library import router
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

app = FastAPI(
    title="Library Management System - Era Biz Internship",
    description="FastAPI + Supabase backend for internship evaluation"
)

@app.exception_handler(IntegrityError)
async def integrity_error_handler(request: Request, exc: IntegrityError):
    if "unique constraint" in str(exc).lower():
        return JSONResponse(
            status_code=409,
            content={"detail": "Unique constraint violation - value already exists"}
        )
    return JSONResponse(
        status_code=500,
        content={"detail": "Database error"}
    )

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():
    create_db_and_tables()

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)