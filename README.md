# Invisibility - Invisible Code Attack Detection Tool

A cross-platform tool for detecting invisible Unicode-based attacks in source code, including homoglyphs, bidirectional text overrides, and zero-width characters.

## Features

- **Homoglyph Detection**: Identifies characters that visually mimic ASCII but use different Unicode code points
- **BiDi Attack Detection**: Finds bidirectional text override characters that manipulate code rendering
- **Zero-Width Detection**: Locates invisible characters that can hide malicious intent
- **Multiple Interfaces**: CLI, VS Code extension, and GitHub Actions integration

## Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/your-org/invisibility.git
cd invisibility

# Create and activate virtual environment
# Windows:
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS:
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"
```

See [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md#8-development-environment-setup) for detailed setup instructions.

### Usage

```bash
# Scan a file
invisibility scan path/to/file.py

# Scan a directory
invisibility scan src/ --recursive

# Output as JSON
invisibility scan src/ --format json

# Output as SARIF (for CI/CD)
invisibility scan src/ --format sarif > results.sarif
```

## Development

See [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md) for detailed development guidelines.

### Running Tests

```bash
pytest tests/ -v
```

### Linting

```bash
ruff check .
mypy core/ api/ cli/
```

## Team

- **B C H Benjamin** - Team Lead, Core Engine & Integration API
- **Neha Khan** - CLI Interface
- **C Yogeetha** - VS Code Extension  
- **Hemanth M** - CI/CD Integration
