from fastapi import FastAPI

app = FastAPI(title="Gestão Coletivo Preta Velha")


@app.get("/api/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
