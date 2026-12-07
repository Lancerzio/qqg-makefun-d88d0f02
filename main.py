from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")
EXCUSE = (
    "I set the cache TTL to zero; since the database went down, "
    "every response has been a fresh 503."
)


if __name__ == "__main__":
    ENTRY_PATH.write_text(EXCUSE, encoding="utf-8")
