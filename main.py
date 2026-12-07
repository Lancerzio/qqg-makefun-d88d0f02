from pathlib import Path

excuse = "I set the cache TTL to zero; since the database went down, every response has been a fresh 503."
Path("/output/entry.txt").write_text(excuse, encoding="utf-8")
