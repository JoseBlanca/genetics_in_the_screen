# Genetics on Screen

Database and website of fiction films and TV about genetics (published at jblanca.net/movies/).

**Start by reading `docs/HANDOFF.md`** for the project state, conventions, decisions and open items.

Essentials:
- Run Python with `uv run`.
- Edit entries only through `scripts/update_entry.py`, and add them through `scripts/add_entry.py`.
- Download only through `scripts/webget.py`.
- Validate with `uv run scripts/validate.py`.
- Never edit `/Users/jose/webs/web_jblanca`: it is the curator's website, managed by another session.
- Agents never commit; give each agent its own scratch folder.
- The curator decides methodology; ask before changing the rubric (`agents/evaluate_titles.md`) or the curator rulings.
