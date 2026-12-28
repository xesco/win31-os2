"""Extract or verify the Joliet tree from this specific MODE1/2352 dump."""
import argparse
import hashlib
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path

SHA256 = "5ee54d3584d5895f794acbfc34d308fea6d14563520e4b261739ef80b67c4b5f"


def sector_data(image, start, size):
    blocks = (size + 2047) // 2048
    return b"".join(image[i*2352+16:i*2352+2064]
                    for i in range(start, start + blocks))[:size]


def extent(record):
    return int.from_bytes(record[2:6], "little"), int.from_bytes(record[10:14], "little")


def records(image, parent, directory):
    data = sector_data(image, *extent(directory))
    pos = 0
    while pos < len(data):
        length = data[pos]
        if not length:
            pos += 2048 - pos % 2048
            continue
        entry = data[pos:pos + length]
        pos += length
        raw = entry[33:33 + entry[32]]
        if raw in (b"\x00", b"\x01"):
            continue
        name = raw.decode("utf-16-be").removesuffix(";1")
        if name in ("", ".", "..", ".git") or "/" in name or "\\" in name:
            raise ValueError(name)
        path = parent / name
        yield path, entry
        if entry[25] & 2:
            yield from records(image, path, entry)


def timestamp(entry):
    year, month, day, hour, minute, second, offset = entry[18:25]
    zone = timezone(timedelta(minutes=15 * (offset if offset < 128 else offset - 256)))
    return datetime(year + 1900, month, day, hour, minute, second, tzinfo=zone).timestamp()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["extract", "verify"])
    parser.add_argument("image", type=Path)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    image = args.image.read_bytes()
    if hashlib.sha256(image).hexdigest() != SHA256:
        raise SystemExit("Unexpected image SHA-256")
    extracting = args.action == "extract"
    if extracting and args.root.is_dir():
        print(f"{args.root} already exists. Verifying existing files.")
        extracting = False
    if extracting:
        args.root.mkdir()
    descriptor = sector_data(image, 18, 2048)
    count = total = 0
    for path, entry in records(image, args.root, descriptor[156:]):
        if entry[25] & 2:
            if extracting:
                path.mkdir()
            continue
        data = sector_data(image, *extent(entry))
        if extracting:
            with path.open("xb") as out:
                out.write(data)
            stamp = timestamp(entry)
            os.utime(path, (stamp, stamp))
        if path.is_symlink() or not path.is_file() or path.read_bytes() != data:
            raise SystemExit(f"File mismatch: {path}")
        count += 1
        total += len(data)
    if (count, total) != (15071, 180765724):
        raise SystemExit(f"Unexpected totals: {count} files, {total} bytes")
    print(f"Verified {count} disc files, {total} bytes")


if __name__ == "__main__":
    main()
