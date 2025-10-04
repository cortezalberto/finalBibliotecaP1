# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**Biblioteca Escolar** - School library management system for tracking book inventory and loans.

- **Language**: Python 3.10+ (requires match/case syntax)
- **Dependencies**: Standard library only (csv, pathlib)
- **Data Storage**: CSV file (`catalogo.csv`)
- **Target Users**: School librarians, administrative staff, library assistants

## Common Commands

### Running the Application
```bash
# Activate virtual environment first (if exists)
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Unix/MacOS

# Run the application
python main.py
```

### Testing
No test suite currently implemented. When adding tests, use Python's built-in unittest or pytest.

### Manual Testing Reference
See `HISTORIAS_USUARIOS.md` for comprehensive test scenarios and acceptance criteria for each feature.

## Architecture

This is a single-file application (`main.py`) organized into functional sections:

### Core Data Structure
- **Catalog**: `dict[str, int]` mapping book titles (strings) to available quantity (integers)
- All title lookups are **case-insensitive** via `_find_key_case_insensitive()`
- Title normalization: whitespace is collapsed and trimmed via `_normalize_title()`

### Functional Organization

1. **Utilities & Validation** (lines 27-89)
   - Input validation functions: `_is_positive_int()`, `_is_strict_positive_int()`
   - Title normalization and case-insensitive lookup
   - User input helpers: `_leer_titulo()`, `_leer_entero_no_negativo()`, `_leer_entero_positivo()`

2. **Persistence Layer** (lines 91-176)
   - `cargar_catalogo(path)`: Load catalog from CSV, returns empty dict if file missing
   - `guardar_catalogo(catalogo, path)`: Save catalog to CSV
   - `importar_catalogo(path, modo, catalogo)`: Import with 'replace' or 'merge' mode
     - Merge mode: keeps existing values on conflict
   - `exportar_catalogo(catalogo, path)`: Wrapper for guardar_catalogo

3. **Business Logic** (lines 178-239)
   - `agregar_titulo()`: Add new book title (prevents duplicates)
   - `consultar()`: Check availability of a title
   - `prestar()`: Loan books (decrements quantity, validates availability)
   - `devolver()`: Return books (increments quantity)
   - `listar_agotados()`: List titles with 0 copies
   - `mostrar_catalogo()`: Display all titles sorted alphabetically (case-insensitive)

4. **Interactive Menu** (lines 241-353)
   - Uses Python 3.10+ `match/case` for menu dispatch
   - Auto-loads `catalogo.csv` on startup if exists
   - Auto-saves on exit (option 0)
   - Handles Ctrl+C gracefully

### Key Design Decisions

- **Case-insensitive matching**: Users can search/add titles in any case, but original casing is preserved
  - Uses `str.casefold()` for Unicode-aware comparisons
  - All lookups go through `_find_key_case_insensitive()`
- **No external dependencies**: Uses only Python standard library
- **Graceful degradation**: Invalid CSV rows are skipped with warnings, not fatal errors
- **Merge conflicts**: When importing with merge mode, existing values always win
  - Policy: Keep current value, report conflicts to user
- **Private functions**: Prefixed with `_` to indicate internal use
- **No user tracking**: System only tracks total available quantity, not individual loans or borrowers
- **Stateless validation**: All input validation happens via helper functions before business logic

## CSV Format

Default file: `catalogo.csv`

```csv
titulo,cantidad
Don Quijote,5
Cien Años de Soledad,3
```

- **Columns**: `titulo` (string), `cantidad` (non-negative integer)
- **Encoding**: UTF-8
- Invalid rows (empty titles, non-numeric quantities) are skipped with warnings

## Configuration

- `DEFAULT_PATH`: Set to `Path("catalogo.csv")` at line 24
- Can be changed at runtime via menu option 9 (temporary, session-only)

## Important Business Rules

See `HISTORIAS_USUARIOS.md` for full business rules (RN-001 through RN-062). Key rules:

- **RN-003**: No duplicate titles allowed (case-insensitive check)
- **RN-016**: Cannot loan more books than available
- **RN-022**: Returns don't validate against previous loans (simplified design)
- **RN-035**: MERGE mode always keeps existing values on conflict
- **RN-056-058**: All searches use Unicode-aware `casefold()` for case-insensitive matching

## Data Flow

1. **Startup**: `main()` → `menu()` → `cargar_catalogo(DEFAULT_PATH)` → populates `catalogo` dict
2. **User operations**: Menu loop executes business functions that modify `catalogo` in-place
3. **Exit**: Option 0 → `guardar_catalogo(catalogo, path_actual)` → CSV file written
4. **Emergency exit**: Ctrl+C → terminates without saving

## Common Pitfalls

- Don't forget `_normalize_title()` when adding new input paths
- All catalog lookups must use `_find_key_case_insensitive()`, never direct dict access for user input
- Return values: Business functions return `bool` for success/failure, lookup functions return `int|None`
- CSV errors are non-fatal by design - always continue processing valid rows

## Project Constraints (Academic Context)

This is an academic project with **strict technical restrictions** for evaluation:

### ✅ Allowed
- Dictionaries (`dict[str, int]`)
- Modular functions
- Exceptions (ONLY for file I/O operations)
- Python standard library (csv, pathlib)
- `match/case` syntax (required for menu)

### ❌ Prohibited
- **Lambda functions** (automatic penalty: max score 50%)
- **Classes/OOP** (automatic penalty: max score 50%)
- Exceptions for flow control
- External dependencies
- Other persistence formats (JSON, pickle, etc.)

### Critical Requirements
- Titles with quantity=0 must NOT be deleted from catalog
- All searches must be case-insensitive using `casefold()`
- Menu must be persistent (loop until exit)
- Must implement all 15 user stories (HU-001 to HU-015)

See `RUBRICA.md` for complete grading criteria and penalties.

## Related Documentation

- `README.md`: Comprehensive user guide with examples and use cases
- `HISTORIAS_USUARIOS.md`: User stories with acceptance criteria and business rules (RN-001 to RN-062)
- `RUBRICA.md`: Grading rubric with evaluation criteria and penalties
- `rubricaFinal.json`: Machine-readable rubric specification
- `main.py`: Single-file implementation with inline documentation