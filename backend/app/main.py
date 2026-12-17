from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.bootstrap import initialize_application
from app.core.migrations import upgrade_database
from app.features.accounts.router import router as accounts_router
from app.features.auth.router import router as auth_router
from app.features.patients.router import router as patients_router
from app.features.permissions.router import router as permissions_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    upgrade_database()
    initialize_application()
    yield


app = FastAPI(title="Gestão Coletivo Preta Velha", lifespan=lifespan)
app.include_router(auth_router, prefix="/api")
app.include_router(accounts_router, prefix="/api")
app.include_router(patients_router, prefix="/api")
app.include_router(permissions_router, prefix="/api")


@app.get("/api/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
