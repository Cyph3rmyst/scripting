# Scripting

Scripting for security and system administration using Python. This repository documents the development of lightweight, repeatable automation tools designed to streamline reconnaissance, log parsing, task orchestration, and environment management without relying on heavy third-party frameworks.

## Technical Direction

* **Security Automation:** Writing custom scripts for target enumeration, payload generation, credential auditing, and automated vulnerability verification.

* **System Administration:** Automating routine OS-level tasks including user and permission management, file system monitoring, scheduled backups, and service health checks.


* **Workflow Orchestration:** Chaining CLI utilities,  and subprocess executions into cohesive pipelines for repeatable operational workflows.

## Repository Structure

* `/security` — Scripts for reconnaissance, fuzzing, encoding/decoding, and offensive/defensive helper utilities.
* `/sysadmin` — Automation scripts for system maintenance, resource monitoring, and configuration management.
* `/parsers` — Log analyzers, regex extractors, and data conversion tools.
* `/notes` — Concise references on Python standard library modules (`os`, `subprocess`, `argparse`, `re`, `pathlib`) and best practices for CLI tool design.

## Core Tooling

* **Languages & Environments:** Python 3, Bash / Shell, virtual environments (`venv`)
* **Core Python Libraries:** `os`, `sys`, `subprocess`, `argparse`, `re`, `json`, `requests`, `paramiko`
* **CLI & Scheduling:** `cron`, `systemd` timers, `jq`, `awk`, `sed`, `grep`
