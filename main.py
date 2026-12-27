import os

# Expected closer for each opener byte; 0 for closers.
EXPECT = [0] * 256
EXPECT[40] = 41   # ( -> )
EXPECT[91] = 93   # [ -> ]
EXPECT[123] = 125  # { -> }

# Delete every byte that is not a bracket or LF. Bracket bytes are ASCII and
# never occur inside a multi-byte UTF-8 sequence, so byte-level filtering is
# exact for any valid UTF-8 input (BOM, NUL, emoji, other scripts included).
KEEP = b"()[]{}"
DELETE = bytes(b for b in range(256) if b not in KEEP and b != 10)


def balanced(line):
    if len(line) & 1:
        return False
    if len(line) >= 64:
        # Fast path for long lines: deleting an adjacent matched pair keeps
        # a sequence balanced iff it was balanced, and bytes.replace does
        # this at C speed. A balanced non-empty sequence always contains
        # such a pair, so a pass that changes nothing means unbalanced.
        # Cap the passes so deep nests (one pair per pass) fall through to
        # the stack check on the reduced line instead.
        for _ in range(6):
            reduced = line.replace(b"()", b"").replace(b"[]", b"").replace(b"{}", b"")
            if not reduced:
                return True
            if reduced == line:
                return False
            line = reduced
        if len(line) & 1:
            return False
    stack = []
    push = stack.append
    pop = stack.pop
    expect = EXPECT
    for c in line:
        e = expect[c]
        if e:
            push(e)
        elif stack and stack[-1] == c:
            pop()
        else:
            return False
    return not stack


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    if not data:
        lines = []
    else:
        lines = data.translate(None, DELETE).split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()  # trailing LF terminates the last line
    out = [b"true" if balanced(line) else b"false" for line in lines]
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "wb") as f:
        if out:
            f.write(b"\n".join(out) + b"\n")


main()
