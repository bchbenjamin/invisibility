# Tests

**Owners:** All Team Members

## Purpose
This directory contains all test files for the project.

## Structure
```
tests/
├── core/          # Core engine tests (Benjamin)
├── api/           # API integration tests (Benjamin)
├── cli/           # CLI tests (Neha Khan)
├── vscode-ext/    # VS Code extension tests (C Yogeetha)
├── ci/            # CI/CD integration tests (Hemanth M)
└── integration/   # Cross-component integration tests (All)
```

## Who Should Edit This
Each team member is responsible for tests in their area:
- **Benjamin:** Core engine and API tests
- **Neha Khan:** CLI tests
- **C Yogeetha:** VS Code extension tests
- **Hemanth M:** CI/CD integration tests
- **All:** Integration tests that span multiple components

## Testing Framework
- Python: `pytest`
- TypeScript/JavaScript: VS Code extension test framework

## Running Tests
```bash
# Run all tests
pytest tests/ -v

# Run specific component tests
pytest tests/core/ -v
pytest tests/cli/ -v
```
