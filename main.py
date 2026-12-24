#!/usr/bin/env python3
"""Copy the bundled entry.png to /output/entry.png."""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    output_dir = "/output"
    destination = os.path.join(output_dir, "entry.png")

    if not os.path.isfile(source) or os.path.getsize(source) == 0:
        raise FileNotFoundError(f"missing or empty source image: {source}")

    source_size = os.path.getsize(source)
    if source_size > 1048576:
        raise ValueError(
            f"source image exceeds 1 MiB limit: {source_size} bytes > 1048576 bytes"
        )

    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, destination)

    if os.path.getsize(destination) != os.path.getsize(source):
        raise OSError("copied image size does not match source image")
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
