import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pokedex_agent.agent.routes import agent_router
from pokedex_agent.settings import Settings
from pokedex_agent.agent import language_model
from pokedex_agent.conversation.routes import conversation_router
import uvicorn


def main() -> None:
    _ = language_model.get_language_model()  # Warm-up the model
    app = FastAPI()
    app.include_router(agent_router, prefix="/api/v1/agent")
    app.include_router(conversation_router, prefix="/api/v1/conversation")
    
    static_path = os.path.join(os.getcwd(), "static")
    app.mount("/static", StaticFiles(directory=static_path), name="static")


    @app.get("/")
    async def read_index():
        return FileResponse(os.path.join(static_path, "index.html"))

    uvicorn.run(app, host="0.0.0.0", port=Settings.load().port)
