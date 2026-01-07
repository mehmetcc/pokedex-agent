from fastapi import FastAPI
from pokedex_agent.routes import router
from pokedex_agent.settings import Settings
from pokedex_agent import language_model
import uvicorn


def main() -> None:
    _ = language_model.get_language_model() # Warm-up the model
    app = FastAPI()
    app.include_router(router, prefix="/api")

    uvicorn.run(app, host="0.0.0.0", port=Settings.load().port)
