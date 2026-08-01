# Changelog

All notable changes to the **agent-session-manager** platform are documented in this file.

## [1.0.0] - 2026-08-01

### Added
- Agent Session Store (`src/agent_session_manager/core/session_store.py`).
- Session Concurrency Lock Manager (`src/agent_session_manager/locking/session_lock.py`).
- Context History Compactor (`src/agent_session_manager/compaction/context_compactor.py`).
- Modular OpenTofu / Terraform IaC blueprints (`terraform/modules/`).
- Kubernetes Kustomize base and environment overlays (`deployment/kubernetes/`).
- Comprehensive Pytest test suite (`tests/`).
- Complete enterprise documentation suite (`docs/`).
