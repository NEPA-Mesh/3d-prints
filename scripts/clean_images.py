#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Remove hidden data from each image: location, camera, serial number, date, names and comments.

The script keeps only the parts of a file that a program must have to show the picture. It removes
all other parts, also parts that it does not know. The picture does not lose quality.

    python3 clean_images.py photo.jpg folder    clean these photos and folders
    python3 clean_images.py                     clean all images in this repository

It needs only Python. It replaces each file. Refer to runbooks/clean-photos.md.
"""
import os
import struct
import sys
import zlib
from pathlib import Path

CAN_CLEAN = {".jpg", ".jpeg", ".jpe", ".jfif", ".png", ".apng", ".webp", ".gif"}
CANNOT_CLEAN = {".heic", ".heif", ".hif", ".avif", ".jxl", ".jp2", ".tif", ".tiff", ".bmp", ".psd",
                ".dng", ".raw", ".cr2", ".cr3", ".nef", ".arw", ".orf", ".rw2", ".raf"}
PNG_START = b"\x89PNG\r\n\x1a\n"
PNG_KEEP = {b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"cHRM", b"gAMA", b"iCCP", b"sBIT", b"sRGB", b"cICP",
            b"mDCV", b"cLLI", b"bKGD", b"hIST", b"pHYs", b"sPLT", b"acTL", b"fcTL", b"fdAT"}
WEBP_KEEP = {b"VP8 ", b"VP8L", b"VP8X", b"ALPH", b"ANIM", b"ANMF", b"ICCP"}
GIF_KEEP = {b"NETSCAPE2.0", b"ANIMEXTS1.0"}  # how many times an animation plays


def orientation(tiff):
    """Return which side of the photo is up (1 to 8). A phone photo is sideways without it."""
    try:
        order = {b"II": "<", b"MM": ">"}[tiff[:2]]
        start = struct.unpack_from(order + "I", tiff, 4)[0]
        for i in range(struct.unpack_from(order + "H", tiff, start)[0]):
            tag, kind, _, value = struct.unpack_from(order + "HHIH", tiff, start + 2 + 12 * i)
            if tag == 0x0112 and kind == 3 and 1 <= value <= 8:
                return value
    except (KeyError, struct.error):
        pass
    return 1


def only_orientation(value):
    """Return Exif data that has the orientation and nothing else."""
    return b"MM\0*" + struct.pack(">IHHHIHHI", 8, 1, 0x0112, 3, 1, value, 0, 0)


def clean_jpeg(data):
    start, rest, turn, pos = b"\xff\xd8", b"", 1, 2
    while True:
        if data[pos] != 0xFF:
            raise ValueError("bad JPEG marker")
        while data[pos] == 0xFF:
            pos += 1
        marker = data[pos]
        pos += 1
        if marker == 0xD9:  # the end: ignore all data after it, such as a hidden second photo
            break
        size = struct.unpack_from(">H", data, pos)[0]
        body = data[pos + 2:pos + size]
        if size < 2 or len(body) != size - 2:
            raise ValueError("the JPEG is not complete")
        pos += size
        segment = bytes([0xFF, marker]) + struct.pack(">H", size) + body
        if marker == 0xE0 and body.startswith(b"JFIF\0") and len(body) >= 14:
            start += b"\xff\xe0\x00\x10" + body[:12] + b"\0\0"  # without its small preview
        elif marker == 0xE1 and body.startswith(b"Exif\0\0"):
            found = orientation(body[6:])
            turn = found if turn == 1 else turn
        elif marker == 0xE2 and body.startswith(b"ICC_PROFILE\0"):
            rest += segment
        elif marker == 0xEE and body.startswith(b"Adobe"):
            rest += segment
        elif 0xE0 <= marker <= 0xEF or marker == 0xFE:
            continue
        else:
            rest += segment
        if marker == 0xDA:  # the picture data continues to the next marker
            end = pos
            while True:
                end = data.index(b"\xff", end)
                if data[end + 1] == 0 or 0xD0 <= data[end + 1] <= 0xD7:
                    end += 2
                elif data[end + 1] == 0xFF:
                    end += 1
                else:
                    break
            rest += data[pos:end]
            pos = end
    if turn != 1:
        exif = b"Exif\0\0" + only_orientation(turn)
        start += b"\xff\xe1" + struct.pack(">H", len(exif) + 2) + exif
    return start + rest + b"\xff\xd9"


def clean_png(data):
    chunks, turn, pos, kind = [], 1, 8, b""
    while kind != b"IEND":
        size, kind = struct.unpack_from(">I4s", data, pos)
        chunk = data[pos:pos + 12 + size]
        if len(chunk) != 12 + size:
            raise ValueError("the PNG is not complete")
        pos += len(chunk)
        if kind == b"eXIf":
            turn = orientation(chunk[8:-4])
        elif kind in PNG_KEEP:
            chunks.append(chunk)
    if turn != 1:
        body = b"eXIf" + only_orientation(turn)
        chunks.insert(1, struct.pack(">I", len(body) - 4) + body + struct.pack(">I", zlib.crc32(body)))
    return PNG_START + b"".join(chunks)


def clean_webp(data):
    chunks, turn, pos = [], 1, 12
    end = 8 + struct.unpack_from("<I", data, 4)[0]
    if end > len(data):
        raise ValueError("the WebP is not complete")
    while pos + 8 <= end:
        kind, size = struct.unpack_from("<4sI", data, pos)
        body = data[pos + 8:pos + 8 + size]
        if len(body) != size:
            raise ValueError("the WebP is not complete")
        pos += 8 + size + size % 2
        if kind == b"EXIF":
            turn = orientation(body[6:] if body.startswith(b"Exif\0\0") else body)
        elif kind in WEBP_KEEP:
            chunks.append((kind, body))
    if chunks and chunks[0][0] == b"VP8X":
        body = chunks[0][1]
        flags = body[0] & ~0x0C  # no Exif, no XMP
        if turn != 1:
            flags |= 0x08
            chunks.append((b"EXIF", only_orientation(turn)))
        chunks[0] = (b"VP8X", bytes([flags]) + body[1:])
    out = b"WEBP" + b"".join(k + struct.pack("<I", len(b)) + b + b"\0" * (len(b) % 2) for k, b in chunks)
    return b"RIFF" + struct.pack("<I", len(out)) + out


def clean_gif(data):
    def blocks(pos):
        while data[pos]:
            pos += 1 + data[pos]
        return pos + 1

    def colors(flags):
        return 3 << ((flags & 7) + 1) if flags & 0x80 else 0

    pos = 13 + colors(data[10])
    out = data[:pos]
    while data[pos] != 0x3B:
        start = pos
        if data[pos] == 0x2C:
            pos = blocks(pos + 11 + colors(data[pos + 9]))
            out += data[start:pos]
        elif data[pos] == 0x21:
            pos = blocks(pos + 2)
            if data[start + 1] == 0xF9 or (data[start + 1] == 0xFF and data[start + 3:start + 14] in GIF_KEEP):
                out += data[start:pos]
        else:
            raise ValueError("bad GIF block")
    return out + b"\x3b"


def cleaner(data):
    """Find the type of image from its content. The name of a file can be wrong."""
    if data.startswith(b"\xff\xd8\xff"):
        return clean_jpeg
    if data.startswith(PNG_START):
        return clean_png
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return clean_webp
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return clean_gif
    return None


def images(target):
    """Give each file in a folder. Do not follow links: they can point to a file outside the folder."""
    if target.is_file():
        yield target
    for folder, subfolders, names in os.walk(target):
        subfolders[:] = sorted(name for name in subfolders if name != ".git")
        for path in sorted(Path(folder) / name for name in names):
            if path.is_file() and not path.is_symlink():
                yield path


def main():
    targets = [Path(name) for name in sys.argv[1:]] or [Path(__file__).resolve().parent.parent]
    failed = False
    for target in targets:
        if not target.exists():
            print(f"- {target}: there is no file or folder with this name.")
            failed = True
        for path in images(target):
            where = path if path == target else path.relative_to(target)
            data = path.read_bytes()
            clean = cleaner(data)
            if clean is None:
                if path == target or path.suffix.lower() in CAN_CLEAN | CANNOT_CLEAN:
                    print(f"- {where}: cannot remove hidden data from this type of file. Save it as JPEG or PNG.")
                    failed = True
                continue
            try:
                result = clean(data)
            except (ValueError, IndexError, struct.error):
                print(f"- {where}: cannot read this image. Export it again as JPEG or PNG.")
                failed = True
                continue
            if result != data:
                path.write_bytes(result)
                print(f"Removed hidden data from {where}")
    if not failed:
        print("The images have no hidden data.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
