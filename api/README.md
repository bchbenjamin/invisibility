# Integration API

**Owner:** B C H Benjamin (Team Lead)

## Purpose
This directory contains the integration layer that provides a unified API for all interfaces (CLI, VS Code, CI/CD) to access the core detection engine.

## Responsibilities
- Standardized interface to core detection engine
- Common data models and types
- Result formatting and serialization
- API versioning and compatibility

## Who Should Edit This
- **Primary:** B C H Benjamin
- **Others:** Coordinate with Benjamin for API changes that affect your interface

## Key Files (to be implemented)
- `interface.py` - Main API interface
- `models.py` - Data models and types
- `__init__.py` - Package initialization

## Integration Points
- Used by: CLI (Neha Khan), VS Code Extension (C Yogeetha), CI/CD (Hemanth M)
