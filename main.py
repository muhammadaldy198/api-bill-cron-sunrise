from pathlib import Path

MESSAGE = (
    "Month gone: my 3am cron fired in 38 timezones, billing every sunrise. "
    "Cron deleted; clock confiscated."
)


assert 1 <= len(MESSAGE) <= 140
assert len(MESSAGE.split()) <= 20


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
