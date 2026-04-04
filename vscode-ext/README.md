# VS Code Extension

**Owner:** C Yogeetha

## Purpose
This directory contains the Visual Studio Code extension for real-time detection of invisible code attacks.

## Responsibilities
- VS Code extension development (TypeScript)
- Diagnostic provider for inline warnings
- Settings and configuration UI
- Inline decorations and highlighting
- Extension packaging and marketplace publishing

## Who Should Edit This
- **Primary:** C Yogeetha
- **Others:** Contact C Yogeetha before making extension-related changes

## Key Files (to be implemented)
- `src/extension.ts` - Extension entry point
- `src/diagnostics.ts` - Diagnostic provider
- `src/commands.ts` - Command implementations
- `package.json` - Extension manifest
- `tsconfig.json` - TypeScript configuration

## Technology Stack
- TypeScript
- VS Code Extension API
- Node.js 18+

## Dependencies
- Uses the Integration API (`api/`) to access core detection
- Coordinate with Benjamin for API changes
