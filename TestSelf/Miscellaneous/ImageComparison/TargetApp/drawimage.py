#!/usr/bin/env python
import struct, sys, zlib

def chunk(name, data):
    return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))

def png(lastBlue, level):
    rows = bytes([0, 255, 0, 0, 0, 255, 0, 0, 0, 0, 255, 0, 0, lastBlue])
    header = struct.pack(">IIBBBBB", 2, 2, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(rows, level)) + chunk(b"IEND", b"")

sys.stdout.buffer.write(png(int(sys.argv[1]), int(sys.argv[2])))
