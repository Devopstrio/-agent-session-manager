from fastapi import FastAPI
from .api.routes import router

app = FastAPI(
    title="agent-session-manager",
    description="Enterprise AI Agent Session Management Engine & Distributed Lock Controller",
    version="1.0.0"
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.agent_session_manager.main:app", host="0.0.0.0", port=8080, reload=True)
