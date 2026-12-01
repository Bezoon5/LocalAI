# LocalAI Workbench | GitHub-ready Windows build

**Start with [INSTALL_WINDOWS.md](INSTALL_WINDOWS.md).** It provides detailed, step-by-step instructions for installing Ollama, downloading a local model, building the Windows EXE and running offline.

## Included
- `app.py`: native Windows desktop chat UI
- `core.py`: Ollama local API, SQLite chat history, document extraction and keyword retrieval
- `claude_api.py`: optional manually selected Claude Opus 5.5 cloud adapter
- `requirements.txt`: Python dependencies
- `tests/`: automated smoke tests
- `build_windows.bat`: local Windows build
- `installer.iss`: optional Inno Setup installer
- `.github/workflows/windows-build.yml`: GitHub Actions Windows build
- `.gitignore`: excludes build outputs, keys and local data

## What this package is

This is a **freshly reconstructed, streamlined repository**, not an exact copy of the previous v8 source. The earlier v8 archive was unavailable in the active workspace when preparing this consolidated package. Rather than silently substitute a different application, this distinction is explicit.

### Implemented in this reconstruction
- Local Ollama text chat with model selection
- Saved conversations and user-added memory
- Local document indexing and keyword retrieval for PDF, DOCX, XLSX, TXT and code/text files
- Manual Claude Opus 5.5 cloud option with per-request confirmation
- Windows EXE and installer build scripts

### Not included from the earlier v8 plan
- Autonomous code-change approval workflow, project-specific workspaces, GPU telemetry dashboard, workflow planner, iterative review automation, voice or vision interface, semantic vector search.

**Security:** The database is unencrypted. Do not upload API keys or private data to GitHub. Model downloads require internet. Claude uses cloud API and is not offline.

**Validation:** Source syntax and automated tests can be run on Linux. Windows EXE compilation and actual RTX 5060 Ti inference must be verified on Windows.
