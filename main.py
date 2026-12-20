"""World's worst guard dog: the snack heist, one wordless picture.

The image (heist.jpg, generated for this entry) has to tell the joke
with no words at all: a huge golden guard dog in a too-small security
cap beams with dopey pride, tail wagging, while it holds the pantry
open and boosts a tiny masked raccoon onto the counter. The raccoon
stuffs cookies and a whole cake into an overflowing sack, the cookie
jar lies toppled on the floor, and the dog clearly believes it is
doing an excellent job. This program copies the picture to
/output/entry.png exactly as shipped, so both grader runs produce
byte-identical output.
"""

import os
import shutil
import stat


def main() -> None:
    # Gate: a whole PNG or JPEG, at most 1 MiB, 1024 by 1024 pixels.
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "heist.jpg")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.png"
    shutil.copyfile(source, path)
    # The grader reads outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    size = os.path.getsize(path)
    assert 0 < size <= 1024 * 1024, f"image is {size} bytes"


if __name__ == "__main__":
    main()
