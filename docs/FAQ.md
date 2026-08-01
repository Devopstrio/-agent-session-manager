# Frequently Asked Questions (FAQ)

### Q1: What is agent-session-manager?
`agent-session-manager` is an enterprise control plane managing multi-turn agent conversation state, session concurrency locking, and context compaction.

### Q2: Why is session locking necessary?
When parallel multi-agent tool execution loops run, distributed locks prevent race conditions and concurrent mutation of conversation context histories.

### Q3: How do I run the Pytest test suite?
Run `pytest -v tests/` in the root directory to execute all unit, integration, and API tests.
