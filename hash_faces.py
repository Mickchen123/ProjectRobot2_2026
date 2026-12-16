import hashlib
import json
import sys
from pathlib import Path

from PIL import Image


def face_digest(path):
    with Image.open(path) as image:
        payload = image.convert("RGB").tobytes()
    return hashlib.sha256(payload).hexdigest()


def main():
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python hash_faces.py face_image1 face_image2 ...")
    records = []
    for argument in sys.argv[1:]:
        path = Path(argument)
        records.append({"file": path.name, "sha256": face_digest(path)})
    print(json.dumps(records, indent=2))


if __name__ == "__main__":
    main()
