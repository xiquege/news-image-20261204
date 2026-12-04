"""Copy entry.png (the Dec 4 front page) to the grader's output folder."""

import os, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
PICTURE = os.path.join(BASE, "entry.png")
BYTE_CAP = 1_048_576
SIDE_CAP = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def picture_dims(path):
    """Read (width, height) out of a PNG header; (0, 0) for other files."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if header[:8] != PNG_MAGIC or header[12:16] != b"IHDR":
        return 0, 0
    wide = int.from_bytes(header[16:20], "big")
    tall = int.from_bytes(header[20:24], "big")
    return wide, tall


def run():
    """Check the picture against the gates, then copy it out."""
    total = os.path.getsize(PICTURE)
    wide, tall = picture_dims(PICTURE)
    if total > BYTE_CAP:
        print(f"entry.png is {total} bytes, over the {BYTE_CAP} byte cap")
    if wide == 0:
        print("entry.png is not a PNG file")
    elif wide > SIDE_CAP or tall > SIDE_CAP:
        print(f"entry.png is {wide} by {tall}, over the {SIDE_CAP} cap")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.png")
    shutil.copyfile(PICTURE, destination)
    os.chmod(destination, 0o644)
    print(f"wrote entry.png ({total} bytes, {wide}x{tall}) to {destination}")


run()
