"""He Baked It Bigger Than Himself.

One original picture for the make.fun bounty "One Image: A Friendly
Robot Trying to Bake Bread": a tiny flour-dusted kitchen robot in a
crooked chef hat balances on a stool, beaming with pride as it holds
up a hilariously lopsided sourdough loaf bigger than itself. The
program writes that picture to /output/entry.png.
"""

import os
import shutil

MAX_BYTES = 1024 * 1024  # the gate takes at most 1 MiB


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if os.path.isdir("/output"):
        dest = "/output/entry.png"
    else:
        dest = os.path.join(here, "entry.png")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise ValueError(f"entry picture is {size} bytes, over the 1 MiB gate")
    with open(source, "rb") as f:
        header = f.read(3)
    if header[:2] != b"\xff\xd8":
        raise ValueError("entry picture is not a JPEG")

    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
