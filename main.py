"""Contest entry for Bitcoin Next Friday: One Number, One Reason."""

from pathlib import Path

ENTRY_LINE = "Bitcoin settles at $96,400 on 2026-12-18 as quarterly CME options expiry forces dealer gamma hedging to cap spot just below the $96,500 call wall."


def main() -> None:
    payload = f"{ENTRY_LINE}\n"
    try:
        Path("/output/entry.txt").write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
