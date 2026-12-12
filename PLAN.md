# Uptime Monitor: Plan

Working name: `uptime-monitor` (rename if you like)

## Problem
When a service goes down, I want to know before a user tells me, and I want to see how it behaved over time. I will build a small monitor that checks URLs on a schedule, records results as metrics, shows them on a live dashboard, and sends an alert when a site is down.

## What I will be able to explain in an interview
- What metrics, scraping and alert rules are, and how Prometheus differs from logging
- How a health check can lie (timeouts, slow responses, a site that returns 200 but is broken)
- How I tested code that depends on the network without hitting the network
- How I kept the alert webhook out of git

## Scope for version 1
- A Python checker reads a list of targets from a config file and checks each every N seconds.
- For each target it records: up or down, response time, HTTP status.
- It exposes the results at `/metrics` for Prometheus.
- Prometheus scrapes it and Grafana shows a dashboard (defined as code, not clicked together).
- An alert rule fires when a target is down for more than 2 minutes and sends a message to a Discord webhook.
- Everything runs locally with `docker compose up`.

## Not in version 1
- No paid hosting or cloud services. Everything runs on my own machine.
- No monitoring of anything I do not own or have permission to check. Targets are my own projects, public sites with a gentle interval (60 seconds or more), or a local test container.
- No user accounts, no web UI of my own (Grafana is the UI).

## Tech decisions (I choose, then write them down)
| Decision | Options | My choice |
|---|---|---|
| Language for the checker | Python (I know it) | Python |
| HTTP library | requests or httpx | requests (simple, easy `timeout=`) |
| Metrics library | prometheus_client | prometheus_client (the standard Python library) |
| Config format | YAML (I used it already) | YAML (`yaml.safe_load`, as in my other project) |
| Alerting | Alertmanager to Discord, or Grafana alerting | Alertmanager to Discord (alert rules as code) |
| Tests | pytest, with the network faked | pytest, with the network faked (real sites are slow and flaky) |

## Milestones
| # | Milestone | Done when |
|---|---|---|
| M0 | New repo with `.gitignore`, gitleaks pre-commit hook, CI skeleton | A fake secret is blocked locally and CI runs |
| M1 | Config loader: read targets from YAML and validate them | Tests reject a target with no URL or a bad interval |
| M2 | Single check function: URL in, result out (up/down, status, time) | Tests cover success, 500 error, timeout and unreachable host, with the network faked |
| M3 | Loop that checks every target on a schedule | Runs for 5 minutes against a local test container and records results |
| M4 | `/metrics` endpoint | I can open it in a browser and see my metrics |
| M5 | Docker Compose with checker, Prometheus and Grafana | `docker compose up` shows a live dashboard from a provisioned file |
| M6 | Alert rule and Discord webhook | Stopping my test container sends a message within about 2 minutes |
| M7 | CI with tests, gitleaks and Trivy; README with evidence | All checks green; README has dashboard and alert screenshots and limits |
| M8 (later) | Latency percentiles, a status page, or deploy to a free host | Optional |

## Definition of done for version 1
- [ ] M0 to M7 complete
- [ ] The Discord webhook URL is in a local `.env` file that is gitignored (never in git, never pasted in chat)
- [ ] Tests cover the failure cases, not only the happy path
- [ ] README with problem, architecture, evidence, lessons and limits
- [ ] I can explain every file in it without notes

## Rules
- $0 and no secrets in the repo. Scan before the first commit.
- I write the code. Claude explains, asks questions and reviews.
- Tests come with each milestone, not at the end.
- Only check sites I own or that are fine to check gently.

## First session
Fill in the tech decisions table, then do M0: create the repo with the secrets hook before any application code.