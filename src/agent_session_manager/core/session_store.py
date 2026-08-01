import time
from pydantic import BaseModel
from typing import Dict, List, Any, Optional

class AgentSession(BaseModel):
    session_id: str
    agent_id: str
    user_id: str
    messages: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    created_at: float
    last_accessed_at: float

class SessionStore:
    def __init__(self):
        self.sessions: Dict[str, AgentSession] = {}

    def create_session(self, session_id: str, agent_id: str, user_id: str, initial_metadata: Optional[Dict[str, Any]] = None) -> AgentSession:
        """
        Creates and registers a new multi-turn conversation session for an agent.
        """
        now = time.time()
        session = AgentSession(
            session_id=session_id,
            agent_id=agent_id,
            user_id=user_id,
            messages=[],
            metadata=initial_metadata or {},
            created_at=now,
            last_accessed_at=now
        )
        self.sessions[session_id] = session
        return session

    def get_session(self, session_id: str) -> Optional[AgentSession]:
        session = self.sessions.get(session_id)
        if session:
            session.last_accessed_at = time.time()
        return session

    def append_message(self, session_id: str, role: str, content: str) -> AgentSession:
        session = self.get_session(session_id)
        if not session:
            raise KeyError(f"Session {session_id} not found")

        session.messages.append({
            "role": role,
            "content": content,
            "timestamp": time.time()
        })
        session.last_accessed_at = time.time()
        return session
