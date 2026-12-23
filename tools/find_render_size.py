#!/usr/bin/env python3
"""Finds where another Ignite game (NHL 20, 21) has what NHL 19's 1440p / 4K patch changes.

  python3 tools/find_render_size.py <NHL 19 repo>    (after both games were prepared: out/eboot.elf)

Kravickas's NHL 19 patch (patches/NHL19-Resolution.xml in that repo) changes the choice between 1600x900 and
1920x1080, and a memory request that must be doubled for larger pictures, with the added code in the free bytes
after the last import stub. The other game has the same functions, compiled a little differently: they are found by
the short pieces of code both have. Prints addresses (eboot vaddr + 0x400000, as in the patch files) and writes the
code around the best matches to out/slice-*.bin, for a disassembler. Those hold game code: never share or commit
them, and delete them afterwards (rm out/slice-*.bin).
"""
import re
import struct
import sys
from collections import Counter
from pathlib import Path

BASE = 0x400000
PLACES = {'size': 0x2D3BD70, 'memory': 0x5736EA}  # NHL 19 1.60
PIECE, REACH, SLICE = 7, 900, 1536


class Elf:
    def __init__(self, path):
        self.data = path.read_bytes()
        phoff, = struct.unpack_from('<Q', self.data, 0x20)
        size, count = struct.unpack_from('<HH', self.data, 0x36)
        self.loads = []
        for i in range(count):
            kind, flags, offset, vaddr, _, filesz, memsz, _ = struct.unpack_from('<IIQQQQQQ', self.data, phoff + i * size)
            if kind == 1: self.loads.append((vaddr, offset, filesz, memsz, flags & 1))
        self.code = next((o, o + f, v - o + BASE) for v, o, f, _, x in self.loads if x)  # from, to, address of offset 0

    def around(self, address, before, after):
        at = address - self.code[2]
        return self.data[max(self.code[0], at - before):at + after]

    def places(self, piece, most):
        found, at = [], self.code[0]
        while len(found) <= most:
            at = self.data.find(piece, at, self.code[1])
            if at < 0: return found
            found.append(at + self.code[2])
            at += 1
        return []  # too common to mean anything


def last_stub(elf):
    """The end of the import stubs (jmp [rip+x]; push n; jmp start), and how many equal bytes follow."""
    end = 0
    for m in re.finditer(rb'(?:\xff\x25.{4}\x68.{4}\xe9.{4}){20,}', elf.data[elf.code[0]:elf.code[1]], re.S):
        end = elf.code[0] + m.end()
    if not end: return 0, 0, 0
    n = 0
    while elf.data[end + n] == elf.data[end]: n += 1
    return end + elf.code[2], n, elf.data[end]


def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    old, new = Elf(Path(sys.argv[1]) / 'out/eboot.elf'), Elf(Path('out/eboot.elf'))
    for name, address in PLACES.items():
        code = old.around(address, REACH, REACH)
        votes, seen = Counter(), set()
        for i in range(0, len(code) - PIECE):
            piece = code[i:i + PIECE]
            if piece in seen or len(set(piece)) < 4: continue
            seen.add(piece)
            for hit in new.places(piece, 4): votes[(hit - (i - REACH)) >> 9] += 1
        spots = Counter()
        for block, n in votes.items(): spots[block] = n + votes.get(block + 1, 0)
        print(f'{name}: NHL 19 {address:#x}; the most alike places here (shared pieces of {len(seen)}):')
        kept = []
        for block, n in spots.most_common(40):
            if any(abs(block - k) < 8 for k in kept): continue
            kept.append(block)
            middle = (block << 9) + 512
            print(f'   about {middle:#x}  {n}')
            Path(f'out/slice-{name}-{len(kept)}-{middle:x}.bin').write_bytes(new.around(middle, SLICE, SLICE))
            if len(kept) == 4: break
        Path(f'out/slice-{name}-nhl19-{address:x}.bin').write_bytes(old.around(address, SLICE, SLICE))
    print('1600 and 900 as numbers in the code, close together:')
    wide, high = struct.pack('<I', 1600), struct.pack('<I', 900)
    count = 0
    for at in new.places(wide, 5000):
        near = new.around(at, 72, 76)
        if high in near:
            count += 1
            others = [str(v) for v in (1920, 1080, 1280, 720) if struct.pack('<I', v) in near]
            print(f'   {at:#x}  900 at {at - 72 + near.index(high):#x}, also {", ".join(others) or "none"}')
            if count <= 8: Path(f'out/slice-pair-{count}-{at:x}.bin').write_bytes(new.around(at, 384, 384))
    if not count: print('   none')
    for label, pair in (('as one 8-byte number', wide + high), ('as floats', struct.pack('<ff', 1600, 900))):
        print(f'{label}: {[hex(a) for a in new.places(pair, 200)][:12]}')
    for label, elf in (('NHL 19', old), ('here', new)):
        end, n, byte = last_stub(elf)
        print(f'free after the import stubs, {label}: {end:#x}, {n} bytes of {byte:#04x}')


if __name__ == '__main__':
    main()
