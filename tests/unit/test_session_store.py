from src.agent_session_manager.core.session_store import SessionStore

def test_session_creation_and_append():
    store = SessionStore()
    session = store.create_session("sess-101", "agent-alpha", "user-42")
    assert session.session_id == "sess-101"
    assert session.agent_id == "agent-alpha"

    updated = store.append_message("sess-101", "user", "Hello agent!")
    assert len(updated.messages) == 1
    assert updated.messages[0]["content"] == "Hello agent!"
