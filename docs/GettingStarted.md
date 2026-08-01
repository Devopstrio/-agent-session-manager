# Getting Started Guide: agent-session-manager

Welcome to **agent-session-manager**. This guide provides step-by-step instructions for installation, Python setup, and running test suites.

## Prerequisites

- Python `>= 3.11.0`
- OpenTofu `>= 1.6.0` or Terraform `>= 1.6.0`
- Kubernetes `kubectl` CLI

## Local Installation

```bash
# Clone the repository
git clone https://github.com/Devopstrio/agent-session-manager.git
cd agent-session-manager

# Install package locally
pip install -e .[dev]

# Run automated test suite
pytest -v tests/
```
