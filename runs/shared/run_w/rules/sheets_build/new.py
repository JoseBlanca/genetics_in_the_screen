"""The two sheets written for the shared rules, built from their sources beside this script."""
from pathlib import Path
from lib import S
from rulings import fill
for name in ("scope_check", "enrich_dossiers"):
    (S / f"{name}.md").write_text(fill((Path(__file__).parent / f"{name}.source.md").read_text()))
    print(f"{name}.md")
