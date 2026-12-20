# Genetics on Screen

Database and website of fiction films and TV about genetics (published at jblanca.net/movies/).

**Start by reading `docs/HANDOFF.md`** for the project state, conventions, decisions and open items.

Layout: `works/` (entries, dossiers, images, sources, schema), `docs/` (HANDOFF, rulings,
`theory/`, and `agent_docs/` with the coder sheets and prompts), `code/`, `runs/` (agent working
folders; `runs/archive/` for finished ones), `results/`, `site/`, `cache/`. Old paths in historical
files: `docs/path_map.md`.

Essentials:
- Run Python with `uv run`.
- Edit entries only through `code/update_entry.py`, and add them through `code/add_entry.py`.
- Download only through `code/webget.py`.
- Validate with `uv run code/validate.py`.
- Before writing or changing code, read the `coding` skill (`.claude/skills/coding/`), and tell
  every agent that writes code to read it. Review code with the `reviewing-code` skill and the
  `code-reviewer` agent, not the built-in code review. Checks: `uv run --locked ruff format
  --check`, `ruff check`, `ty check`, `pytest`.
- Never edit `/Users/jose/webs/web_jblanca`: it is the curator's website, managed by another session.
- Agents never commit; give each agent its own scratch folder.
- The curator decides methodology; ask before changing the rubric (`docs/agent_docs/evaluate_titles.md`) or the curator rulings.
