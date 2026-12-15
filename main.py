from fastapi import FastAPI

app = FastAPI(
    title="API Hola mundo",
    description="Práctica Hola mundo con FastAPI.",
    version="1.0.0",
)


@app.get("/api/v1/hola_mundo", status_code=200)
def hola_mundo():
    return {"message": "Hola mundo"}
