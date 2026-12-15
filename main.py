"""Quick Fix, Three Days Later — one status line, written to /output/entry.txt."""

import os

STATUS = (
    "Day 3 status: five-minute quick fix shipped ✅ Two rewrites and "
    "one new database later, the typo I came to fix is a protected "
    "heritage site. Guided tours hourly; please don't touch the exhibit."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")


if __name__ == "__main__":
    main()
