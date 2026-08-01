<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90"/>

<h1>agent-session-manager</h1>

<p><strong>Enterprise AI Agent Session Management Engine & Distributed Lock Controller</strong></p>

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?style=flat-square)](https://python.org)
[![Session Manager](https://img.shields.io/badge/Session-State_Manager-8B5CF6?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Executive Summary

The **agent-session-manager** repository delivers an enterprise-grade session state control plane for multi-agent autonomous applications. It manages multi-turn conversation state persistence, distributed concurrency locking across parallel tool calls, and token-efficient context compaction.

## Business Problem

Operating multi-agent LLM systems at enterprise scale presents complex state and concurrency challenges:
- **Context Race Conditions**: Concurrent execution workers modifying the same conversation history produce fragmented context states.
- **Token Inflation**: Accumulating unpruned message histories causes exponential token consumption and API cost inflation.
- **State Fragmentation**: Lack of centralized multi-turn session persistence leads to disconnected agent interactions.

## Business Value

- **Centralized Session State Store**: Persists multi-turn conversation sessions, message histories, user IDs, and metadata.
- **Distributed Concurrency Lock Engine**: Prevents race conditions during parallel multi-agent tool calls via owner-based TTL locking.
- **Context History Compaction Engine**: Compacts long message histories into token-efficient summaries to optimize LLM context windows.

## Architecture

![Architecture Diagram](images/architecture.png)

### High-Level Execution Sequence

```mermaid
graph TD
    ClientAgents["Multi-Agent Fleet Runtime"] --> SessionStore["Distributed Agent Session Store"]
    ClientAgents --> LockManager["Session Distributed Concurrency Lock Manager"]
    SessionStore --> ContextCompactor["Context History Compaction Engine"]
    SessionStore --> Cache["Redis Distributed Session Cache"]
```

## Core Components

- **Agent Session Store (`src/agent_session_manager/core/session_store.py`)**: Manages multi-turn conversation sessions and message append operations.
- **Session Concurrency Lock Manager (`src/agent_session_manager/locking/session_lock.py`)**: Manages distributed session locking with TTL auto-expiration.
- **Context Compactor (`src/agent_session_manager/compaction/context_compactor.py`)**: Compacts historical messages to reduce context window token consumption.
- **FastAPI Async Session API (`src/agent_session_manager/api/routes.py`)**: REST endpoints for session creation, locking, message appending, and compaction.

## Repository Structure

```
agent-session-manager/
├── .github/                      # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/                 # Mermaid sequence flow diagrams
├── deployment/                   # Kubernetes manifests & Kustomize environment overlays
├── docs/                         # Enterprise architectural, deployment, & operational guides
├── examples/                     # Real-world request/response JSON payloads
├── images/                       # High-resolution architecture & workflow diagrams
├── src/agent_session_manager/    # Python Session source (api, compaction, core, locking)
├── terraform/                    # Multi-cloud OpenTofu / Terraform IaC modules
├── tests/                        # Unit, integration, and API test suites
├── Dockerfile                    # Container build specification
├── docker-compose.yml            # Multi-container local orchestration
├── pyproject.toml                # PEP 621 package configuration
└── README.md                     # Accelerator documentation manual
```

## Capabilities

- **Multi-Turn Session Persistence**: Tracks messages, user context, and custom metadata.
- **Distributed Concurrency Locking**: Owner-based lock acquisition and release with TTL safety.
- **Token-Efficient Context Summarization**: Truncates and summarizes long conversation tails.
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for AWS VPC, IAM, ECS, and CloudWatch metrics.

## Technology Stack

- **Core Session Engine**: Python 3.11+, FastAPI 0.110+, Pydantic v2
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Containerization**: Docker, Docker Compose, Kubernetes 1.28+
- **Quality Assurance**: Pytest 8.0+, GitHub Actions CI

## Implementation

```bash
# Clone repository
git clone https://github.com/Devopstrio/agent-session-manager.git
cd agent-session-manager

# Install in editable mode
pip install -e .[dev]

# Run automated unit and integration tests
pytest -v tests/
```

## Deployment

### OpenTofu / Terraform Provisioning

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

### Kubernetes Kustomize Deployment

```bash
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## API Reference

- `GET /health` &mdash; Returns session manager service health status and version.
- `POST /api/v1/sessions/create` &mdash; Creates a new agent session.
- `GET /api/v1/sessions/{session_id}` &mdash; Retrieves session details and messages.
- `POST /api/v1/sessions/message/append` &mdash; Appends a message to session history.
- `POST /api/v1/sessions/lock/acquire` &mdash; Acquires a distributed concurrency lock.
- `POST /api/v1/sessions/lock/release` &mdash; Releases a session concurrency lock.
- `POST /api/v1/sessions/compact` &mdash; Triggers context history compaction.

## Examples

- [`examples/create-session/`](examples/create-session/) &mdash; Session creation payload
- [`examples/session-locking/`](examples/session-locking/) &mdash; Session locking payload
- [`examples/context-compaction/`](examples/context-compaction/) &mdash; Context compaction payload

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities. Session data access requires sanitized tenant tokens and role-based permissions.

## Observability

The platform exports structured CloudWatch log groups (`/aws/agent-session-manager/agent-session-manager`) and metric alarms for session lock contention warnings.

## Scalability

Horizontal pod autoscaling (HPA) overlays scale session manager controller replicas dynamically based on active session volume.

## Multi-cloud Strategy

Infrastructure blueprints support AWS ECS/VPC deployment with modular extensions for Redis cluster session replication across cloud regions.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including Redis cluster synchronization and Redlock multi-node lock safety.

## Contribution

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for community standards and contribution workflows.

---

<div align="center">
© 2026 Devopstrio — Engineering the Autonomous Enterprise.
</div>
