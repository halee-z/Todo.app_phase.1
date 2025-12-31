# UV Quick Reference Guide

This project uses **UV** as the modern, fast Python package manager and environment manager.

## What is UV?

UV is a fast Python package installer and resolver written in Rust. It's designed to be a drop-in replacement for pip, pip-tools, and virtualenv, but much faster.

## Installation

### First-time UV Installation

```bash
# On macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

After installation, restart your terminal or run:
```bash
source ~/.bashrc  # or ~/.zshrc on macOS
```

## Common UV Commands

### Project Setup

```bash
# Sync project (create venv + install dependencies)
uv sync

# Sync with specific Python version
uv sync --python 3.13
```

### Running the Application

```bash
# Run using the project script
uv run todo

# Run Python file directly
uv run python src/main.py

# Run as a module
uv run python -m src.main
```

### Adding Dependencies (Future)

```bash
# Add a package
uv add <package-name>

# Add a dev dependency
uv add --dev <package-name>

# Example: Add pytest for testing
uv add --dev pytest
```

### Managing Virtual Environment

```bash
# UV automatically creates and manages .venv/
# To activate manually (if needed):

# On macOS/Linux
source .venv/bin/activate

# On Windows
.venv\Scripts\activate
```

### Useful Commands

```bash
# Show UV version
uv --version

# Show project info
uv tree

# Update UV itself
uv self update

# Clean cache
uv cache clean
```

## Project Files

### `.python-version`
Specifies the Python version for this project (3.13). UV will use this automatically.

### `pyproject.toml`
Contains project metadata and dependencies. UV reads this to set up the environment.

### `uv.lock` (auto-generated)
Lock file for reproducible installs. Commit this to version control.

## Why UV?

- ⚡ **10-100x faster** than pip
- 🔒 **Reliable**: Uses lock files for reproducibility
- 🎯 **Simple**: One tool instead of pip + virtualenv + pip-tools
- 🦀 **Modern**: Written in Rust, actively maintained
- ✅ **Compatible**: Works with existing Python projects

## Troubleshooting

### UV command not found

Make sure UV is in your PATH. Restart your terminal after installation.

### Python version mismatch

UV will automatically use Python 3.13 based on `.python-version`. If you need to override:
```bash
uv sync --python 3.13
```

### Dependencies not found

Run `uv sync` to ensure all dependencies are installed.

### Clear cache and reinstall

```bash
uv cache clean
uv sync --reinstall
```

## Comparison with Traditional Tools

| Task | Traditional | UV |
|------|-------------|-----|
| Create venv | `python -m venv .venv` | `uv venv` |
| Install deps | `pip install -r requirements.txt` | `uv sync` |
| Add package | `pip install package` + update requirements | `uv add package` |
| Run script | `python script.py` | `uv run python script.py` |
| Speed | Slow (network bound) | Fast (parallel + cached) |

## Migration Notes

This project was updated from standard Python setup to UV:

**Changes made**:
1. Updated `pyproject.toml` with UV-compatible build system (hatchling)
2. Added `[project.scripts]` for `todo` command
3. Created `.python-version` file
4. Updated `.gitignore` to exclude UV artifacts
5. Updated `README.md` with UV instructions

**Benefits**:
- Faster environment setup
- Reproducible builds with lock file
- Simpler dependency management
- Modern Python tooling

## Resources

- UV Documentation: https://docs.astral.sh/uv/
- UV GitHub: https://github.com/astral-sh/uv
- Astral (creators): https://astral.sh/

---

**Note**: UV is recommended but optional. The project still works with standard Python tools if needed.
