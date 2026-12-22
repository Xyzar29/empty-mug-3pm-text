"""Write one 3 PM text from an empty desk mug to /output/entry.txt."""

import os

TEXT = (
    "hi, your mug. it's 3pm, i'm bone dry, and you've typed "
    "'per my last email' four times since lunch. refill me before "
    "the fifth gets us both fired."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"{len(TEXT)} chars: {TEXT}")


if __name__ == "__main__":
    main()
