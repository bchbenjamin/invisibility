# CLI Interface

**Owner:** Neha Khan

## Purpose
This directory contains the command-line interface for the Invisibility tool.

## Responsibilities
- Command-line argument parsing
- File and directory traversal
- Output formatting (text, JSON, SARIF)
- Configuration file support
- User interaction and help text

## Who Should Edit This
- **Primary:** Neha Khan
- **Others:** Contact Neha Khan before making CLI-related changes

## Key Files (to be implemented)
- `main.py` - CLI entry point
- `commands.py` - Command implementations
- `output.py` - Output formatters
- `config.py` - Configuration handling
- `__init__.py` - Package initialization

## Dependencies
- Uses the Integration API (`api/`) to access core detection
- Coordinate with Benjamin for API changes
