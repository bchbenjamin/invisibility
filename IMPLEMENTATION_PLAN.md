# Invisible Code Attack Detection Tool
## Implementation Plan

---

## 1. Project Overview

This project implements a cross-platform tool for detecting invisible Unicode-based attacks in source code. The tool identifies malicious patterns including:

- **Homoglyph Attacks**: Characters that visually resemble ASCII but are different Unicode code points
- **Bidirectional (BiDi) Text Attacks**: RTL override characters that manipulate text rendering
- **Zero-Width Characters**: Invisible characters that can hide malicious intent
- **Confusable Sequences**: Unicode sequences that appear identical to legitimate code

The tool will support multiple interfaces: CLI, IDE extensions, and CI/CD integration.

---

## 2. Team Structure

| Role | Member | Focus Areas | Workload |
|------|--------|-------------|----------|
| **Team Lead** | B C H Benjamin | Core detection engine (Python), Integration layer, Architecture | Moderate (internship accommodated) |
| **Neha Khan** | A | CLI interface, File I/O, Testing framework | Full |
| **C Yogeetha** | B | IDE Extensions (VS Code), Documentation | Full |
| **Hemanth M** | C | CI/CD Integration, GitHub Actions, Reporting | Full |

---

## 3. Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interfaces                          │
├─────────────┬─────────────────────┬─────────────────────────────┤
│    CLI      │   VS Code Extension │     CI/CD (GitHub Actions)  │
│(Neha Khan)  │    (C Yogeetha)     │         (Hemanth M)         │
└──────┬──────┴──────────┬──────────┴──────────────┬──────────────┘
       │                 │                         │
       └─────────────────┼─────────────────────────┘
                         │
              ┌──────────▼──────────┐
              │   Integration API   │
              │    (Benjamin)       │
              └──────────┬──────────┘
                         │
              ┌──────────▼──────────┐
              │  Core Detection     │
              │  Engine (Python)    │
              │    (Benjamin)       │
              └─────────────────────┘
```

---

## 4. Module Breakdown

### 4.1 Core Detection Engine (Benjamin)
**Language:** Python 3.10+

**Files:**
- `core/detector.py` - Main detection logic
- `core/patterns.py` - Unicode pattern definitions
- `core/scanner.py` - File scanning utilities
- `core/report.py` - Report generation (JSON/SARIF)

**Key Classes:**
```python
class InvisibleCodeDetector:
    def scan_file(path: str) -> ScanResult
    def scan_content(content: str, filename: str) -> ScanResult
    def scan_directory(path: str, recursive: bool) -> List[ScanResult]

class DetectionPattern:
    # Homoglyphs, BiDi, Zero-width, Confusables
    
class ScanResult:
    file: str
    findings: List[Finding]
    severity: Severity
```

### 4.2 Integration API (Benjamin)
**Language:** Python (with JSON interface for cross-language)

**Files:**
- `api/interface.py` - Unified API for all frontends
- `api/config.py` - Configuration management
- `api/formatters.py` - Output formatters (JSON, SARIF, text)

### 4.3 CLI Interface (Neha Khan)
**Language:** Python (argparse/click)

**Files:**
- `cli/main.py` - Entry point
- `cli/commands.py` - Subcommands
- `cli/output.py` - Terminal formatting

### 4.4 VS Code Extension (C Yogeetha)
**Language:** TypeScript

**Files:**
- `vscode-ext/src/extension.ts` - Extension entry
- `vscode-ext/src/diagnostics.ts` - Problem highlighting
- `vscode-ext/src/commands.ts` - Extension commands

### 4.5 CI/CD Integration (Hemanth M)
**Language:** YAML + Python wrapper

**Files:**
- `ci/action.yml` - GitHub Action definition
- `ci/entrypoint.py` - Action entry point
- `ci/sarif_reporter.py` - SARIF output for code scanning

---

## 5. Development Timeline

### Phase 1: Foundation (Week 1-2)

| Day | Benjamin (Team Lead) | Neha Khan | C Yogeetha | Hemanth M |
|-----|---------------------|----------|----------|----------|
| 1-2 | Set up project structure, Python virtual env | Set up CLI scaffolding | Set up VS Code ext scaffolding | Set up GitHub Action template |
| 3-4 | Implement `patterns.py` (Unicode patterns DB) | Design CLI argument structure | Design extension UI mockups | Define CI workflow YAML |
| 5-7 | Implement core `detector.py` v1 | Implement file traversal | Learn VS Code Extension API | Create Docker container base |

**Milestone 1:** Core detection for BiDi attacks working ✓

### Phase 2: Core Development (Week 3-4)

| Day | Benjamin (Team Lead) | Neha Khan | C Yogeetha | Hemanth M |
|-----|---------------------|----------|----------|----------|
| 8-10 | Expand detector: homoglyphs, zero-width | Implement scan command | Implement diagnostic provider | Implement SARIF reporter |
| 11-12 | Implement `scanner.py` for file handling | Add output formatters (text/json) | Add inline decorations | Add PR comment integration |
| 13-14 | Create Integration API (`api/interface.py`) | Connect CLI to core API | Connect extension to core | Connect action to core |

**Milestone 2:** All components talking to core API ✓

### Phase 3: Integration & Polish (Week 5-6)

| Day | Benjamin (Team Lead) | Neha Khan | C Yogeetha | Hemanth M |
|-----|---------------------|----------|----------|----------|
| 15-17 | Performance optimization, batch processing | Add config file support | Add settings UI | Add caching, parallel scans |
| 18-19 | Write integration tests | Write CLI tests | Write extension tests | Write CI tests |
| 20-21 | Bug fixes, API refinements | CLI polish, help text | Extension polish | Action marketplace prep |

**Milestone 3:** Feature-complete beta ✓

### Phase 4: Testing & Release (Week 7-8)

| Day | Benjamin (Team Lead) | Neha Khan | C Yogeetha | Hemanth M |
|-----|---------------------|----------|----------|----------|
| 22-24 | Cross-platform testing coordination | Ubuntu/Windows CLI testing | Extension testing | Action testing on repos |
| 25-26 | Final integration, version tagging | PyPI packaging prep | VS Marketplace prep | Action marketplace prep |
| 27-28 | Release coordination, documentation review | Release CLI | Publish extension | Publish action |

**Final Release:** All components published ✓

---

## 6. Task Dependencies

```
                  ┌─────────────────┐
                  │ Project Setup   │
                  │   (All, Day 1)  │
                  └────────┬────────┘
                           │
            ┌──────────────┼──────────────┐
            │              │              │
            ▼              ▼              ▼
      ┌───────────┐  ┌───────────┐  ┌───────────┐
      │ CLI Setup │  │ VSC Setup │  │ CI Setup  │
      │(A, Day 2) │  │(B, Day 2) │  │(C, Day 2) │
      └─────┬─────┘  └─────┬─────┘  └─────┬─────┘
            │              │              │
            │              │              │
            │      ┌───────▼───────┐      │
            │      │ Core Detector │      │
            │      │(Benjamin,D3-7)│      │
            │      └───────┬───────┘      │
            │              │              │
            │      ┌───────▼───────┐      │
            │      │Integration API│      │
            │      │(Benjamin,D13) │      │
            │      └───────┬───────┘      │
            │              │              │
            ▼              ▼              ▼
      ┌─────────────────────────────────────────┐
      │     All Components Integrate with API   │
      │              (Day 14 onwards)           │
      └─────────────────────────────────────────┘
```

**Key Dependency Notes:**
- CLI, Extension, and CI scaffolding can proceed in parallel (no blocking)
- Core detector is the critical path - Benjamin prioritizes this
- Integration API must be ready by Day 13 for all frontends to connect
- Testing phases are independent per component

---

## 7. Detailed Task Assignments

### Benjamin (Team Lead) - Core Engine & Integration

**Week 1-2:**
1. [ ] Initialize Python project structure with `pyproject.toml`
2. [ ] Create `core/patterns.py` with Unicode pattern definitions
   - Homoglyph mapping (Cyrillic а → Latin a, etc.)
   - BiDi override characters (U+202A-E, U+2066-9)
   - Zero-width characters (U+200B-D, U+FEFF)
   - Confusable sequence database
3. [ ] Implement `core/detector.py` base class
4. [ ] Add line/column position tracking for findings

**Week 3-4:**
5. [ ] Implement `core/scanner.py` for directory traversal
6. [ ] Create `api/interface.py` - the unified API all frontends use
7. [ ] Implement JSON and SARIF output formats
8. [ ] Add configuration schema (`api/config.py`)

**Week 5-6:**
9. [ ] Write comprehensive unit tests for core
10. [ ] Performance profiling and optimization
11. [ ] Integration testing with all frontends
12. [ ] Documentation for API usage

### Neha Khan - CLI Interface

**Week 1-2:**
1. [ ] Set up CLI project structure
2. [ ] Implement argument parser (`scan`, `check`, `config`)
3. [ ] Create file/directory input handling
4. [ ] Stub output (pending core API)

**Week 3-4:**
5. [ ] Connect to Benjamin's Integration API
6. [ ] Implement text output formatter (colored terminal)
7. [ ] Implement JSON output mode
8. [ ] Add `--fix` flag for auto-remediation suggestions

**Week 5-6:**
9. [ ] Add `.invisiblerc` config file support
10. [ ] Write CLI tests (unit + integration)
11. [ ] Cross-platform testing (Windows + Ubuntu)
12. [ ] PyPI packaging and documentation

### C Yogeetha - VS Code Extension

**Week 1-2:**
1. [ ] Initialize VS Code extension (Yeoman generator)
2. [ ] Learn VS Code Extension API basics
3. [ ] Design UI/UX mockups for diagnostics
4. [ ] Set up TypeScript build pipeline

**Week 3-4:**
5. [ ] Implement DiagnosticCollection for problems
6. [ ] Add inline decorations for detected characters
7. [ ] Create "Scan File" and "Scan Workspace" commands
8. [ ] Connect to Python core (spawn process or language server)

**Week 5-6:**
9. [ ] Add settings UI (enable/disable pattern types)
10. [ ] Implement quick-fix code actions
11. [ ] Write extension tests
12. [ ] Prepare for VS Code Marketplace

### Hemanth M - CI/CD Integration

**Week 1-2:**
1. [ ] Create GitHub Action directory structure
2. [ ] Write `action.yml` with inputs/outputs
3. [ ] Create Dockerfile for action
4. [ ] Test action locally with `act`

**Week 3-4:**
5. [ ] Implement SARIF reporter for GitHub code scanning
6. [ ] Add PR comment integration
7. [ ] Implement caching for faster re-runs
8. [ ] Connect to Python core in container

**Week 5-6:**
9. [ ] Add parallel scanning for large repos
10. [ ] Write action integration tests
11. [ ] Create example workflows
12. [ ] Prepare for GitHub Marketplace

---

## 8. Development Environment Setup

### Prerequisites

**All Platforms:**
- Python 3.10+ 
- Node.js 18+ (for VS Code extension development - C Yogeetha only)
- Git
- VS Code (recommended editor)

### 8.1 Manual Setup Instructions

Follow these steps based on your operating system:

#### Windows Setup

1. **Clone the repository:**
   ```cmd
   git clone https://github.com/your-org/invisibility.git
   cd invisibility
   ```

2. **Create Python virtual environment:**
   ```cmd
   python -m venv .venv
   ```

3. **Activate virtual environment:**
   ```cmd
   .venv\Scripts\activate
   ```

4. **Install Python dependencies:**
   ```cmd
   pip install -e ".[dev]"
   ```

5. **(VS Code extension only) Install Node.js dependencies:**
   ```cmd
   cd vscode-ext
   npm install
   cd ..
   ```

6. **Verify installation:**
   ```cmd
   python -m pytest --version
   python --version
   ```

#### Ubuntu/Linux Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-org/invisibility.git
   cd invisibility
   ```

2. **Create Python virtual environment:**
   ```bash
   python3 -m venv .venv
   ```

3. **Activate virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

4. **Install Python dependencies:**
   ```bash
   pip install -e ".[dev]"
   ```

5. **(VS Code extension only) Install Node.js dependencies:**
   ```bash
   cd vscode-ext
   npm install
   cd ..
   ```

6. **Verify installation:**
   ```bash
   python -m pytest --version
   python --version
   ```

**Note:** Remember to activate the virtual environment every time you start working:
- Windows: `.venv\Scripts\activate`
- Linux/macOS: `source .venv/bin/activate`

### 8.2 Project Structure

```
invisibility/
├── .github/
│   └── workflows/
│       ├── ci.yml           # Project CI
│       └── test-action.yml  # Test our GitHub Action
├── core/                    # Python core (Benjamin)
│   ├── __init__.py
│   ├── detector.py
│   ├── patterns.py
│   ├── scanner.py
│   └── report.py
├── api/                     # Integration API (Benjamin)
│   ├── __init__.py
│   ├── interface.py
│   ├── config.py
│   └── formatters.py
├── cli/                     # CLI Interface (Neha Khan)
│   ├── __init__.py
│   ├── main.py
│   ├── commands.py
│   └── output.py
├── vscode-ext/              # VS Code Extension (C Yogeetha)
│   ├── src/
│   │   ├── extension.ts
│   │   ├── diagnostics.ts
│   │   └── commands.ts
│   ├── package.json
│   └── tsconfig.json
├── ci/                      # GitHub Action (Hemanth M)
│   ├── action.yml
│   ├── Dockerfile
│   ├── entrypoint.py
│   └── sarif_reporter.py
├── tests/                   # All tests
│   ├── core/
│   ├── cli/
│   ├── vscode-ext/
│   └── ci/
├── docs/                    # Documentation
├── pyproject.toml           # Python project config
├── setup.ps1                # Windows setup
├── setup.sh                 # Linux setup
└── README.md
```

### 8.3 Python Dependencies (`pyproject.toml`)

```toml
[project]
name = "invisibility"
version = "0.1.0"
description = "Invisible Unicode attack detection tool"
requires-python = ">=3.10"
dependencies = [
    "unicodedata2>=15.0.0",
    "confusables>=1.2.0",
    "rich>=13.0.0",
    "click>=8.1.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=4.0.0",
    "mypy>=1.0.0",
    "ruff>=0.1.0",
]

[project.scripts]
invisibility = "cli.main:main"

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]

[tool.ruff]
line-length = 100
target-version = "py310"

[tool.mypy]
python_version = "3.10"
strict = true
```

### 8.4 VS Code Workspace Settings

Create `.vscode/settings.json`:
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python",
    "python.testing.pytestEnabled": true,
    "python.testing.pytestArgs": ["tests"],
    "editor.formatOnSave": true,
    "[python]": {
        "editor.defaultFormatter": "charliermarsh.ruff"
    },
    "typescript.tsdk": "vscode-ext/node_modules/typescript/lib"
}
```

---

## 9. Communication & Coordination

### Daily Standups
- **Format:** Async text update in team chat (Discord/Slack/Teams)
- **Time:** Each member posts by 10 AM their local time
- **Content:** What I did yesterday | What I'm doing today | Any blockers

### Weekly Sync (Sundays)
- **Duration:** 30-45 minutes video call
- **Agenda:**
  1. Demo completed work
  2. Review upcoming week tasks
  3. Address integration issues
  4. Adjust timeline if needed

### Code Reviews
- All PRs require 1 approval before merge
- Benjamin reviews all PRs touching `core/` or `api/`
- Component owners review their respective areas

### Branching Strategy
```
main
├── develop
│   ├── feature/core-detector      (Benjamin)
│   ├── feature/cli-interface      (Neha Khan)
│   ├── feature/vscode-extension   (C Yogeetha)
│   └── feature/ci-integration     (Hemanth M)
```

---

## 10. Risk Mitigation

| Risk | Impact | Mitigation |
|------|--------|------------|
| Core API delayed | High - blocks all frontends | Benjamin prioritizes API; frontends use mock data |
| Team member unavailable | Medium | Modular design allows others to continue |
| Cross-platform bugs | Medium | CI tests on both Windows + Ubuntu |
| Unicode edge cases | Low | Comprehensive test suite with real attack samples |

### Fallback Plan
If a component is significantly delayed:
1. Other members can assist after completing their tasks
2. Scope can be reduced (e.g., defer VS Code extension to v1.1)
3. Benjamin can allocate weekend time for critical path items

---

## 11. Definition of Done

A task is complete when:
- [ ] Code is written and passes linting (ruff/ESLint)
- [ ] Unit tests are written with >80% coverage
- [ ] Code is reviewed and approved
- [ ] Documentation is updated
- [ ] Works on both Windows and Ubuntu

---

## 12. Quick Reference

### Commands

**Run tests:**
```bash
# Python tests
pytest tests/ -v

# VS Code extension tests
cd vscode-ext && npm test

# All tests with coverage
pytest tests/ --cov=core --cov=api --cov=cli
```

**Run linting:**
```bash
# Python
ruff check .
mypy core/ api/ cli/

# TypeScript
cd vscode-ext && npm run lint
```

**Build:**
```bash
# Python package
pip install build
python -m build

# VS Code extension
cd vscode-ext && npm run compile
```

### Key Contacts
- **Benjamin (Team Lead):** Core/API questions, architecture decisions
- **Neha Khan:** CLI questions, testing framework
- **C Yogeetha:** VS Code extension, TypeScript
- **Hemanth M:** CI/CD, GitHub Actions, Docker

---

## Appendix A: Unicode Attack Patterns Reference

### BiDi Override Characters
| Code Point | Name | Risk |
|------------|------|------|
| U+202A | Left-to-Right Embedding | High |
| U+202B | Right-to-Left Embedding | High |
| U+202C | Pop Directional Formatting | Medium |
| U+202D | Left-to-Right Override | Critical |
| U+202E | Right-to-Left Override | Critical |
| U+2066 | Left-to-Right Isolate | High |
| U+2067 | Right-to-Left Isolate | High |
| U+2068 | First Strong Isolate | Medium |
| U+2069 | Pop Directional Isolate | Medium |

### Zero-Width Characters
| Code Point | Name | Risk |
|------------|------|------|
| U+200B | Zero Width Space | High |
| U+200C | Zero Width Non-Joiner | Medium |
| U+200D | Zero Width Joiner | Medium |
| U+FEFF | Zero Width No-Break Space (BOM) | Medium |

### Common Homoglyphs
| Latin | Lookalike | Script |
|-------|-----------|--------|
| a (U+0061) | а (U+0430) | Cyrillic |
| c (U+0063) | с (U+0441) | Cyrillic |
| e (U+0065) | е (U+0435) | Cyrillic |
| o (U+006F) | о (U+043E) | Cyrillic |
| p (U+0070) | р (U+0440) | Cyrillic |
| x (U+0078) | х (U+0445) | Cyrillic |

---

*Last Updated: March 2026*  
*Document Version: 1.0*
