import time
from pydantic import BaseModel
from typing import Dict, Optional

class LockResult(BaseModel):
    session_id: str
    owner_id: str
    acquired: bool
    expires_at: float

class SessionLockManager:
    def __init__(self, default_ttl_seconds: float = 10.0):
        self.default_ttl = default_ttl_seconds
        self.locks: Dict[str, Dict[str, Any]] = {}

    def acquire_lock(self, session_id: str, owner_id: str, ttl_seconds: Optional[float] = None) -> LockResult:
        """
        Acquires a distributed concurrency lock on an active agent session.
        """
        now = time.time()
        ttl = ttl_seconds or self.default_ttl

        existing = self.locks.get(session_id)
        if existing and existing["expires_at"] > now and existing["owner_id"] != owner_id:
            return LockResult(
                session_id=session_id,
                owner_id=owner_id,
                acquired=False,
                expires_at=existing["expires_at"]
            )

        expires_at = now + ttl
        self.locks[session_id] = {"owner_id": owner_id, "expires_at": expires_at}

        return LockResult(
            session_id=session_id,
            owner_id=owner_id,
            acquired=True,
            expires_at=expires_at
        )

    def release_lock(self, session_id: str, owner_id: str) -> bool:
        existing = self.locks.get(session_id)
        if existing and existing["owner_id"] == owner_id:
            del self.locks[session_id]
            return True
        return False
