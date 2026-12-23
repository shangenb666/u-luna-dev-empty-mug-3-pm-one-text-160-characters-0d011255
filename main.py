"""Empty mug at 3 PM, 143 bytes / 143 chars (cap 160 characters).

The mug texts its owner with exact times (empty since 11:47, deadline
3:05), an already-done act of gossip to the kettle, and a named rival --
the blue travel cup -- waiting to take the desk.
"""
import os

LINE = (
    "It's 3:00, I'm empty since 11:47, and I just told the kettle "
    "you're seeing other mugs; refill me by 3:05 or the blue travel "
    "cup gets your desk."
)


def main() -> None:
    # One text message from the empty mug to its owner.
    os.makedirs("/output", exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join("/output", name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(LINE)


if __name__ == "__main__":
    assert len(LINE) == 143 and len(LINE.encode("utf-8")) == 143
    assert len(LINE) <= 160
    main()
