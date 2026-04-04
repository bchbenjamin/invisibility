# CI/CD Integration (GitHub Actions)

**Owner:** Hemanth M

## Purpose
This directory contains the GitHub Action for automated scanning in CI/CD pipelines.

## Responsibilities
- GitHub Action definition and configuration
- Docker container setup
- SARIF report generation
- PR comment integration
- Caching and performance optimization
- GitHub Actions Marketplace publishing

## Who Should Edit This
- **Primary:** Hemanth M
- **Others:** Contact Hemanth M before making CI/CD-related changes

## Key Files (to be implemented)
- `action.yml` - GitHub Action metadata
- `Dockerfile` - Container definition
- `entrypoint.py` - Action entry point
- `reporter.py` - SARIF reporter
- `.github/workflows/` - Workflow examples

## Technology Stack
- Docker
- GitHub Actions
- Python (for entrypoint and reporting)

## Dependencies
- Uses the Integration API (`api/`) to access core detection
- Coordinate with Benjamin for API changes
