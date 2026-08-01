from src.agent_session_manager.compaction.context_compactor import ContextCompactor

def test_context_compaction():
    compactor = ContextCompactor(max_uncompacted_messages=5)
    messages = [{"role": "user", "content": f"msg {i}"} for i in range(12)]
    res = compactor.compact_session_history("sess-101", messages)

    assert res.original_message_count == 12
    assert res.compacted_message_count == 5
    assert res.tokens_saved_estimate > 0
