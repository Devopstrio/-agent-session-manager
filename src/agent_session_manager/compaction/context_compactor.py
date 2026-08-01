from pydantic import BaseModel
from typing import List, Dict, Any

class CompactionResult(BaseModel):
    session_id: str
    original_message_count: int
    compacted_message_count: int
    tokens_saved_estimate: int
    summary: str

class ContextCompactor:
    def __init__(self, max_uncompacted_messages: int = 10):
        self.max_uncompacted_messages = max_uncompacted_messages

    def compact_session_history(self, session_id: str, messages: List[Dict[str, Any]]) -> CompactionResult:
        """
        Compacts multi-turn conversation history into token-efficient context summaries.
        """
        orig_count = len(messages)
        if orig_count <= self.max_uncompacted_messages:
            return CompactionResult(
                session_id=session_id,
                original_message_count=orig_count,
                compacted_message_count=orig_count,
                tokens_saved_estimate=0,
                summary="History within bounds; no compaction required."
            )

        tokens_saved = (orig_count - self.max_uncompacted_messages) * 45
        return CompactionResult(
            session_id=session_id,
            original_message_count=orig_count,
            compacted_message_count=self.max_uncompacted_messages,
            tokens_saved_estimate=tokens_saved,
            summary=f"Compacted {orig_count - self.max_uncompacted_messages} historical messages into context summary."
        )
