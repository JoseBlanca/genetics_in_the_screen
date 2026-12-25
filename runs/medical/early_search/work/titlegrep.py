"""Scratch: titles before 1990 in the IMDb table that carry words of the subject."""
import gzip
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
WORDS = re.compile(
    r"inseminat|insémin|insemin|test[- ]?tube|surrogat|embryo|in vitro|sperm|artificial (concep|preg|mother|birth)|"
    r"künstliche (befr|bes)|retorten|reagenz|leihm|samensp|samenbank|fecondazion|provetta|utero in|banca del seme|"
    r"probeta|proveta|vientre|madre de alquiler|aluguel|fecundaci|fertili[tsz]|infertil|steril|childless|kinderlos|"
    r"éprouvette|eprouvette|mère porteuse|bébé nobel|人工授精|試験管|代理母|精子|人工受精|provrör|reagens|keinoh|koeputki|"
    r"zkumavk|probówk|пробирк|lombik|tüp bebek|donor|father unknown|baby (business|maker|broker|m$)|babymaker|"
    r"\bAID\b|sperma|semence|womb|unborn|designer baby|baby m\b|homuncul|alraune|mandrag|embrión|embrion|ovum|egg donor|"
    r"rent[- ]a[- ]|borrowed (baby|mother)|hired mother|host mother|gene pool|nobel", re.I)
SKIP_TYPES = set(["videoGame"])
with gzip.open(ROOT / "cache/imdb/title.basics.tsv.gz", "rt") as f:
    next(f)
    for line in f:
        c = line.rstrip("\n").split("\t")
        if c[5].isdigit() and int(c[5]) < 1990 and c[1] not in SKIP_TYPES:
            if WORDS.search(c[2]) or WORDS.search(c[3]):
                if "Documentary" not in c[8] and "News" not in c[8] and "Talk" not in c[8] and "Game-Show" not in c[8]:
                    print(c[0], c[5], c[1], c[2], "/", c[3] if c[3] != c[2] else "=", "|", c[8])
