"""Apply the English patch to your own copy of the game (Python 3.8+, nothing to install).

  py apply_patch.py "Your original.nds" [output.nds]
"""
import os, struct, sys, zlib


def parse(p):
    """Yield (source segment, target size, adler, data, inst, addr) per window."""
    if p[:5] != b'\xd6\xc3\xc4\x00\x00':
        raise ValueError('not a plain VCDIFF patch')
    i = 5

    def num():
        nonlocal i
        n = 0
        while True:
            c = p[i]
            i += 1
            n = n << 7 | c & 127
            if c < 128:
                return n
    while i < len(p):
        ind = p[i]
        i += 1
        seg = (0, 0)
        if ind & 1:
            n = num()
            seg = (num(), n)
        total = num()
        end = i + total
        size = num()
        if p[i]:
            raise ValueError('compressed sections are not supported')
        i += 1
        d, s, a = num(), num(), num()
        ad = None
        if ind & 4:
            ad, = struct.unpack_from('>I', p, i)
            i += 4
        D, S, A = p[i:i + d], p[i + d:i + d + s], p[i + d + s:i + d + s + a]
        i += d + s + a
        if i != end:
            raise ValueError('bad window length')
        yield seg, size, ad, D, S, A


def apply(src, p):
    out = bytearray()
    for (lo, _), size, ad, D, S, A in parse(p):
        w = bytearray()
        di = si = ai = 0

        def num(b, i):
            n = 0
            while True:
                c = b[i]
                i += 1
                n = n << 7 | c & 127
                if c < 128:
                    return n, i
        while si < len(S):
            op = S[si]
            si += 1
            if op == 0:
                n, si = num(S, si)
                w += D[di:di + 1] * n
                di += 1
            elif op <= 18:
                n = op - 1
                if not n:
                    n, si = num(S, si)
                w += D[di:di + n]
                di += n
            elif op <= 34:
                n = op - 16 if op > 19 else 0
                if not n:
                    n, si = num(S, si)
                x, ai = num(A, ai)
                w += src[lo + x:lo + x + n]
            else:
                raise ValueError(f'unsupported instruction {op}')
        if len(w) != size or (ad is not None and zlib.adler32(w) != ad):
            raise ValueError('checksum mismatch: this patch needs a different original ROM')
        out += w
    return bytes(out)


if __name__ == '__main__':
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    here = os.path.dirname(os.path.abspath(__file__))
    patch = os.path.join(here, 'patch', 'Xenosaga_I-II_DS_English_v0.9.1.xdelta')
    out = sys.argv[2] if len(sys.argv) == 3 else 'Xenosaga I+II (English v0.9.1).nds'
    if os.path.abspath(out) == os.path.abspath(sys.argv[1]):
        sys.exit('Choose a different output name, so your original is kept.')
    with open(sys.argv[1], 'rb') as f:
        rom = f.read()
    with open(patch, 'rb') as f:
        delta = f.read()
    try:
        result = apply(rom, delta)
    except ValueError as e:
        sys.exit(f'Could not patch: {e}')
    with open(out, 'wb') as f:
        f.write(result)
    print('Done:', out)
