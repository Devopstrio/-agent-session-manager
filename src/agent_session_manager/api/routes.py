from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from ..core.session_store import SessionStore, AgentSession
from ..locking.session_lock import SessionLockManager, LockResult
from ..compaction.context_compactor import ContextCompactor, CompactionResult

router = APIRouter()
store = SessionStore()
lock_manager = SessionLockManager()
compactor = ContextCompactor()

class CreateSessionPayload(BaseModel):
    session_id: str
    agent_id: str
    user_id: str
    initial_metadata: Optional[Dict[str, Any]] = None

class AppendMessagePayload(BaseModel):
    session_id: str
    role: str
    content: str

class AcquireLockPayload(BaseModel):
    session_id: str
    owner_id: str
    ttl_seconds: Optional[float] = None

class ReleaseLockPayload(BaseModel):
    session_id: str
    owner_id: str

class CompactSessionPayload(BaseModel):
    session_id: str

@router.get("/health")
def health_check():
    return {"status": "healthy", "service": "agent-session-manager", "version": "1.0.0"}

@router.post("/api/v1/sessions/create", response_model=AgentSession)
def create_session(payload: CreateSessionPayload):
    return store.create_session(
        payload.session_id,
        payload.agent_id,
        payload.user_id,
        payload.initial_metadata
    )

@router.get("/api/v1/sessions/{session_id}", response_model=AgentSession)
def get_session(session_id: str):
    session = store.get_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

@router.post("/api/v1/sessions/message/append", response_model=AgentSession)
def append_session_message(payload: AppendMessagePayload):
    try:
        return store.append_message(payload.session_id, payload.role, payload.content)
    except KeyError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.post("/api/v1/sessions/lock/acquire", response_model=LockResult)
def acquire_session_lock(payload: AcquireLockPayload):
    return lock_manager.acquire_lock(payload.session_id, payload.owner_id, payload.ttl_seconds)

@router.post("/api/v1/sessions/lock/release")
def release_session_lock(payload: ReleaseLockPayload):
    released = lock_manager.release_lock(payload.session_id, payload.owner_id)
    return {"session_id": payload.session_id, "released": released}

@router.post("/api/v1/sessions/compact", response_model=CompactionResult)
def compact_session_context(payload: CompactSessionPayload):
    session = store.get_session(payload.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    return compactor.compact_session_history(payload.session_id, session.messages)
