# uptime-monitor

A small monitoring stack I am building to learn observability: a Python checker probes URLs on a schedule and exposes metrics, Prometheus scrapes them, Grafana shows a live dashboard, and Alertmanager sends a Discord alert when a site is down.

**Status:** in progress. See [PLAN.md](PLAN.md) for the milestones.

## Stack
Python, Prometheus, Grafana, Alertmanager, Docker Compose, pytest, GitHub Actions, gitleaks

## Security
- gitleaks pre-commit hook plus a CI scan of the full history
- Actions and the scanner image pinned by SHA and digest
- Alert webhook kept in a local `.env` file that is never committed
