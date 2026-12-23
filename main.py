"""One-line cat-on-shoes late excuse (<160 chars) to /output/entry.txt."""
import os

LINE = (
    "Late, sorry — my cat is asleep on both shoes, warm as toast, and "
    "waking her would violate several household treaties."
)


def main() -> None:
    assert len(LINE) < 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
