"""Entry for the make.fun bounty "The Cat Clearly Did Not Knock Over
That Mug" (final rebuild).

Writes one square 1024x1024 picture to /output/entry.png: a huge
orange tabby sits upright against a plain teal background with both
front paws raised high in an exaggerated "hands up, it wasn't me"
surrender pose, huge round eyes staring deadpan at the viewer. At
its feet one bright-red coffee mug lies tipped over beside a single
small neat coffee puddle. No splash, no paw prints, no clutter --
the denial is the joke, and raised paws plus tipped red mug read at
thumbnail size. The artwork, generated with Muse Image 2, is
embedded as base64 in entry_image.py, so the run needs nothing
outside this repository. The bytes are JPEG, which the bounty gate
accepts for /output/entry.png alongside PNG; JPEG keeps this flat
illustration far under the 1 MiB gate at full quality.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from entry_image import image_bytes


MAX_BYTES = 1024 * 1024  # the bounty gate: at most 1 MiB, 1024x1024
EXPECTED_BYTES = 77560  # the embedded picture's exact size


def checked_image_bytes():
    """Return the embedded picture, refusing anything the gate rejects."""
    data = image_bytes()
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("embedded picture is not a JPEG")
    if len(data) != EXPECTED_BYTES:
        raise ValueError("embedded picture size changed")
    if len(data) > MAX_BYTES:
        raise ValueError("embedded picture is over the 1 MiB gate")
    return data


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as handle:
        handle.write(checked_image_bytes())
    os.chmod(output_path, 0o644)
    print(output_path)


if __name__ == "__main__":
    main()
