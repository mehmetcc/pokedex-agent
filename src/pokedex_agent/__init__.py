from fastapi import FastAPI
from pokedex_agent.routes import router
from pokedex_agent.settings import Settings
import uvicorn


def main() -> None:
    app = FastAPI()
    app.include_router(router)

    uvicorn.run(app, host="0.0.0.0", port=Settings.load().port)
