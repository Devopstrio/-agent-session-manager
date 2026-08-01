# Repository Structure Guide

This guide explains the directory layout and module responsibilities.

```
agent-session-manager/
├── .github/                      # CI/CD workflows, issue & PR templates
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
