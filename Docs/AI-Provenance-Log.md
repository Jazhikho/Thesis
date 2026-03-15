# AI Provenance Log

Use this log for significant AI-assisted artifacts in this repository.

## Entry Template

### YYYY-MM-DD - Tool / Model

- Task Purpose:
- Input Materials Used:
- AI Produced:
- Human Actions / Input (Accepted / Rejected / Changed):
- Validation Method:
- Final Approver (if approved):
- Commit Hash (added after commit following human review)

## Entries

### 2025-03-15 - Cursor (Agent)

- **Task Purpose:** Set up the Thesis folder for a Ren'Py game using Cursor project rules adapted for Ren'Py.
- **Input Materials Used:** User rules (project layout, file/folder naming, docs, git, testing); existing `game/` contents and `.gitignore`; Ren'Py conventions (Feniks/organizing, official docs).
- **AI Produced:** Folder structure (`game/Scripts/`, `game/Resources/`, `Docs/`, `Tests/` with .gitkeep where empty); `.gitattributes` for binary assets (images, audio); `.cursor/rules/renpy-standards.mdc` (Ren'Py coding standards); `README.md`; `Docs/GDD.md`, `Docs/Assets.md`; `LICENSE` placeholder; `.gitignore` updated with `.vscode/`, `.idea/`.
- **Human Actions / Input:** Rejected creation of Resources folder (audio and images act as Ren'pY native resource folders), rejected gitattributes (LFS to be avoided). Modified renpy-standards to reflect this, and to add the prinicple of minimal edits to the standards. Modified file structure, added language support and distribution sections. GDD accepted as a template. 
- **Validation Method:** Manual review of created paths and file contents; Ren'Py project still launches from existing `game/` core files.
- **Final Approver:** Christopher B. Del Gesso
- **Commit Hash**: *To be added by moddel following commit*
