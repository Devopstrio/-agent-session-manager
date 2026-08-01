from fastapi.testclient import TestClient
from src.agent_session_manager.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_session_lifecycle_api():
    # 1. Create Session
    create_payload = {
        "session_id": "sess-202",
        "agent_id": "agent-beta",
        "user_id": "user-88"
    }
    res1 = client.post("/api/v1/sessions/create", json=create_payload)
    assert res1.status_code == 200
    assert res1.json()["session_id"] == "sess-202"

    # 2. Acquire Lock
    lock_payload = {"session_id": "sess-202", "owner_id": "worker-1"}
    res2 = client.post("/api/v1/sessions/lock/acquire", json=lock_payload)
    assert res2.status_code == 200
    assert res2.json()["acquired"] is True

    # 3. Release Lock
    release_payload = {"session_id": "sess-202", "owner_id": "worker-1"}
    res3 = client.post("/api/v1/sessions/lock/release", json=release_payload)
    assert res3.status_code == 200
    assert res3.json()["released"] is True
