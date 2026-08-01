# Enterprise Agent Session Manager Implementation Guide

This guide details how to integrate and use the `agent-session-manager` Python SDK.

## 1. Create and Manage Agent Session

```python
from agent_session_manager import SessionStore

store = SessionStore()
session = store.create_session("sess-001", "agent-alpha", "user-10")
store.append_message("sess-001", "user", "Perform analysis")
print(f"Active Session: {session.session_id} | Messages: {len(session.messages)}")
```

## 2. Acquire Distributed Concurrency Lock

```python
from agent_session_manager import SessionLockManager

lock_mgr = SessionLockManager()
lock_res = lock_mgr.acquire_lock("sess-001", owner_id="worker-node-1", ttl_seconds=15.0)
print(f"Lock Acquired: {lock_res.acquired} | Expires: {lock_res.expires_at}")
```

## 3. Compact Context History

```python
from agent_session_manager import ContextCompactor

compactor = ContextCompactor(max_uncompacted_messages=5)
compact_res = compactor.compact_session_history("sess-001", session.messages)
print(f"Saved Tokens: {compact_res.tokens_saved_estimate} | Summary: {compact_res.summary}")
```
