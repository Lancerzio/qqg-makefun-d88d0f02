from pathlib import Path

excuse = "I set the cache TTL to zero to stop serving stale data. The database stopped responding, so no stale data has been served since. Closing as fixed."
Path("/output/entry.txt").write_text(excuse, encoding="utf-8")
