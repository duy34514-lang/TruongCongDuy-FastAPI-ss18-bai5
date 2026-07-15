from fastapi import FastAPI
from database import engine, Base
import models
from routers import students, workshops, registrations

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(students.router)
app.include_router(workshops.router)
app.include_router(registrations.router)


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Hệ thống Quản lý Workshop đang chạy ổn định.",
        "docs_url": "/docs",
        "redoc_url": "/redoc",
    }
